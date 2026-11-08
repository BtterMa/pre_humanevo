# 第三条：绕过数据库版本接口导致测试失败

已在这一条确认本次约定下的 API 克隆问题，并停止向后筛查。第 4 条及以后未进行函数实现审查。

## 身份和版本

| 字段 | 值 |
| --- | --- |
| JSONL 行号 | 3 |
| instance_id | `031b4af5197e` |
| 项目 | `django/django` |
| 类与方法 | `BaseDatabaseWrapper.check_database_version_supported(self)` |
| 文件 | `django/db/backends/base/base.py` |
| base_commit | `737542390af27616d93f86cd418e2d7f3e874b27` |
| commit_sha（任务元数据） | `9ac3ef59f9538cfb520e3607af743532434d1755` |
| version 标签 | `4.1` |

实际源码是该 base_commit 加任务的源码补丁与测试补丁，未使用 pip 安装的 Django 发行版。输入已移动至上级目录；其 SHA256 与第一例审计时的输入一致。

## 生成代码与应有功能

[生成代码](generated.py) 除文档外只有：

```python
def check_database_version_supported(self):
    if Database.sqlite_version_info < (3, 9, 0):
        raise NotSupportedError(
            "SQLite 3.9.0 or later is required (found %s)." % Database.sqlite_version
        )
```

该方法属于所有数据库后端的公共基类，应按当前后端进行版本检查。所需的项目接口是：

- `self.get_database_version()`：由具体后端返回版本元组。
- `self.features.minimum_database_version`：当前后端要求的最低版本；`None` 表示无需检查。
- `self.display_name`：用于错误信息的数据库名称。

这些接口与目标函数处于同一任务补丁构造出的代码状态中。尤其 `get_database_version()` 是同一补丁新增的接口，不能说它在未打补丁的 base_commit 中就已存在。JSONL 不包含完整生成提示，因此不能确定模型当时是否看见过该接口；本次判定依据评测时的目标项目状态。

SQLite 后端在任务补丁后的真实实现为：

```python
def get_database_version(self):
    return self.Database.sqlite_version_info
```

见 [sqlite3/base.py](django-737542390af27616d93f86cd418e2d7f3e874b27/django/db/backends/sqlite3/base.py:162)。公共基类应调用这个接口，而生成函数自行内联了 SQLite 驱动版本读取，还硬编码了 SQLite 阈值和消息，绕过后端抽象。

## 实际失败及其因果

第一层失败是名称解析错误。公共基类模块没有全局 `Database`，原生成函数在创建测试数据库、初始化连接时直接报：

```text
NameError: name 'Database' is not defined
```

这属于普通未定义名称错误，不能仅凭它就确认 API 克隆。为区分两者，做了只修正名称接收者的对照：两处 `Database.sqlite_version...` 改为 `self.Database.sqlite_version...`，其他生成逻辑保持原样，见 [scope_only.py](scope_only.py)。

修正接收者后，测试能启动，但 Django 原项目的测试仍失败：

```text
FAIL: test_check_database_version_supported (backends.sqlite.tests.Tests)
AssertionError: NotSupportedError not raised
```

该测试来自任务的 test_patch，见 [原项目测试](django-737542390af27616d93f86cd418e2d7f3e874b27/tests/backends/sqlite/tests.py:109)。它把 `connection.get_database_version()` 模拟为 `(3, 8)`，并要求抛出：

```text
SQLite 3.9 or later is required (found 3.8).
```

在这个测试中，项目定义的版本接口返回不受支持的版本 `(3, 8)`；生成逻辑绕过该接口，读取本机实际 SQLite **3.53.1**，因而不抛异常。这里已经有“未使用项目接口 → 读取错误来源 → 错误地接受旧版本”的执行证据。

测试通过 mock 验证后端接口契约，运行时没有实际安装 SQLite 3.8。直接读驱动可能在部分真实 SQLite 情形下碰巧给出正确结果，但公共方法仍须遵守后端抽象；本次判定并非声称它在所有 SQLite 环境下都会给出错误结果。

此外，硬编码 SQLite 的方式不适合其他后端，也没有正确实现最低版本为 None 时的提前返回。这些是源码层面的问题，本次没有运行 MySQL、PostgreSQL 或 Oracle 服务来验证它们，不能把相应场景算作已执行失败。

## 修复与对照结果

只在隔离副本里替换目标方法，使用项目接口完成版本读取、阈值判断和错误信息构造，见 [api_fixed.py](api_fixed.py)：

```python
def check_database_version_supported(self):
    minimum_version = self.features.minimum_database_version
    if minimum_version is None:
        return
    database_version = self.get_database_version()
    if database_version < minimum_version:
        required = ".".join(map(str, minimum_version))
        found = ".".join(map(str, database_version))
        raise NotSupportedError(
            f"{self.display_name} {required} or later is required (found {found})."
        )
```

四个阶段运行相同的两项原项目测试：

1. `backends.sqlite.tests.Tests.test_check_database_version_supported`
2. `backends.base.test_base.DatabaseWrapperTests.test_check_database_version_supported_with_none_as_database_version`

| 阶段 | 退出码 | 结果 |
| --- | --- | --- |
| 参考实现 | 0 | 2 项测试通过 |
| 原生成实现 | 1 | 测试数据库初始化时 NameError，尚未执行两项测试主体 |
| 仅修正 Database 接收者 | 1 | 1 项通过，1 项失败：NotSupportedError not raised |
| 使用项目接口的修复实现 | 0 | 同样 2 项测试通过 |

环境为 Python 3.9.23、asgiref 3.4.1、sqlparse 0.4.2、SQLite 3.53.1。没有运行整个 Django 测试套件，没有修改输入 JSONL 或现有评测器；实验目录内的目标模块最终已恢复为参考实现。

## 分类与计数

按用户本次定义，主计数为：

| 类别 | 数量 | 理由 |
| --- | --- | --- |
| 已确认项目内 API 误用 | 0 | 没有证据表明它错误调用了项目内 API；NotSupportedError 的构造本身合法。 |
| 已确认导致测试失败的 API 克隆 | 1 | 将项目版本获取接口的功能内联为 SQLite 驱动访问，连同后端专用检查逻辑绕过接口；排除名称错误后仍导致原项目测试失败。 |

该计数把“绕过后端抽象的手写版本检查”作为一个根因，未将两个驱动属性读取、硬编码阈值和多个失败症状拆成多个克隆。未定义 `Database` 另记为普通名称错误，不重复计入 API 误用。

这里的 API 克隆指本次约定的功能性重写，不是声称运行了文本克隆检测工具，也不是证明模型从某个文件复制了代码。

## 证据与复现

- [annotation.json](annotation.json)：结构化分类与计数。
- [task.json](task.json)：任务原始元数据和补丁。
- [gold.py](gold.py)、[generated.py](generated.py)、[scope_only.py](scope_only.py)、[api_fixed.py](api_fixed.py)：四个实验版本。
- [gold.log](gold.log)、[generated.log](generated.log)、[scope_only.log](scope_only.log)、[api_fixed.log](api_fixed.log)：完整执行输出。
- [execution.json](execution.json)：命令、退出码、输入和源码哈希。

```bash
cd /home/betterman/projects/evaluation_gxy/evaluation/api_audit/results/retrieval_gpt/instances/031b4af5197e
../.venv/bin/python reproduce.py
```

脚本只复现当前第三条记录，不扫描后续记录。
