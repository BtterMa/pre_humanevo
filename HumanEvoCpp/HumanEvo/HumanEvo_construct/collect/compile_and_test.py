"""
###---opencv---###
！clone仓库
1.python3 call_make_repo.py
-----------------
！创建Docker容器
2.docker run -it --name opencv__opencv-env -v ~/HumanEvoCpp/Testbed/opencv__opencv:/root/opencv__opencv ubuntu:22.04 /bin/bash
3.apt update     apt list --upgradable
4.$$$$$https://github.com/opencv/opencv这个是opencv的GitHub仓库，告诉我在wsl2的Ubuntu上面将这个opencv完整编译所需要下载的所有库
-----------------
！安装库
4.1 apt install -y build-essential cmake git                 #基础编译工具
4.2 apt install -y libgtk2.0-dev libgtk-3-dev                #GUI 窗口依赖

4.3.1 安装libjasper-dev会有问题，原因是libjasper1/libjasper-dev 依赖的 xenial-security 源，在新版 Ubuntu（如 20.04/22.04）中还需要额外处理兼容性问题
解决方案<<<<<临时关闭 APT 源签名验证（最快，推荐）直接修改 APT 配置，临时允许未签名的源，这样就能跳过密钥验证安装包
步骤一:编辑APT配置文件，添加允许未签名源的配置
<<<echo "Acquire::AllowInsecureRepositories true;" > /etc/apt/apt.conf.d/99allow-unsigned
<<<echo "Acquire::AllowDowngradeToInsecureRepositories true;" >> /etc/apt/apt.conf.d/99allow-unsigned
步骤二:重新更新源并安装目标库（此时不会再报签名错误）
<<<apt install -y --allow-unauthenticated libjasper1 libjasper-dev
之前虽然替换了阿里云源，但 xenial-security 源的包依然没有合法的公钥签名，APT 默认拒绝安装未认证的包。
--allow-unauthenticated 就是明确告诉 APT：“我确认要安装这个未认证的包”，这在 Docker 容器这种隔离环境中是安全的（不会影响宿主机）
步骤三:安装完成后，建议删除这个临时配置（恢复安全设置）
<<<rm /etc/apt/apt.conf.d/99allow-unsigned

4.3.2 apt install -y libjpeg-dev libpng-dev libtiff-dev libjasper-dev libopenjp2-7-dev libwebp-dev libopenexr-dev          #图像格式依赖
4.4 apt install -y libavcodec-dev libavformat-dev libswscale-dev libv4l-dev v4l-utils libxvidcore-dev libx264-dev libavutil-dev libavfilter-dev #视频处理依赖
4.5 apt install -y libtbb2 libtbb-dev libopenblas-dev liblapack-dev liblapacke-dev libatlas-base-dev gfortran    #并行计算依赖
4.6 apt install -y libeigen3-dev libhdf5-dev libhdf5-serial-dev                     #深度学习 / 数值计算
4.7 apt install -y libgstreamer1.0-dev libgstreamer-plugins-base1.0-dev             #多媒体 / 流媒体
4.8 apt install -y libqt5gui5 libqt5webkit5 libqt5test5                             #Qt 支持
4.9 apt install -y python3-dev python3-pip python3-numpy                            #Python 绑定
4.10 apt install -y libmp3lame-dev libtheora-dev libvorbis-dev libxine2-dev libopencore-amrnb-dev libopencore-amrwb-dev libgoogle-glog-dev libgflags-dev libssl-dev libcurl4-openssl-dev zlib1g-dev

***如果遇到有一些包Unable to locate package libdc1394-25-dev，可能是源的问题，docker镜像太精简了，
***可以先备份cp /etc/apt/sources.list /etc/apt/sources.list.bak
***再替换成官方源或者清华源，最后如有需要再替换回去，cp /etc/apt/sources.list.bak /etc/apt/sources.list
--------------------------
!构建 + 编译
cmake -D CMAKE_BUILD_TYPE=RELEASE -D BUILD_TESTS=ON -D WITH_CUDA=OFF -D CMAKE_CXX_FLAGS="-Wno-deprecated-copy" ..

make -j$(nproc)   || make -j1
---------------------------
!default测试情况汇总
(1)opencv__opencv/build/bin
opencv_test_core                ❌1 FAILED/1424
opencv_test_calib3d             ❌18 FAILED/48
opencv_test_features2d          ❌38 FAILED/49
opencv_test_contrib                NAN
opencv_test_flann               ✔ 1/1
opencv_test_gpu                 NAN
opencv_test_highgu              Not Sure / 32
opencv_test_imgproc             ❌ 7FAILED/167
opencv_test_legacy              ❌ 2 FAILED/10
opencv_test_ml                  ❌ 14 FAILED/18
opencv_test_nonfree             ❌ 19 FAILED/21
opencv_test_objdetect           ❌ 3 FAILED/3
opencv_test_ocl                 全错
opencv_test_photo               ❌ 5 FAILED/6
opencv_test_stitching           ❌ 2 FAILED/2
opencv_test_superres            ❌ 1 FAILED/2
opencv_test_video               ❌ 5 FAILED/16
----------------------------
！操作过程
1.git config --global --add safe.directory /root/opencv__opencv
#执行 Git 提示的命令，将该Docker目录加入 Git 的全局 “安全目录” 白名单,确保对opencv__opencv项目的git操作权限
2.git status    #查看仓库权限，确认状态为 "nothing to commit, working tree clean"       如果有未提交修改，先 git stash 暂存（后续可恢复）
3.git checkout 6c374bebeece731190b2238a2cc831e0175aa0b0
#回滚到修复前的基线版本（PR 对应的原始版本）, 切换到指定 commit（会进入 detached HEAD 状态，属于正常现象）, 执行后终端会提示 HEAD is now at 6c374be...，说明切换成功。
4.创建独立的 patch 文件 nano test_28579.patch    nano core_28579.patch
5.仅应用测试补丁，编译并运行测试（验证测试失败）  git apply test_28579.patch
#若提示冲突，用 --reject 强制应用并生成冲突文件（手动修复 .rej 文件即可）  # git apply --reject test_28579.patch
！！！参数解析 -p1去掉路径前缀   --forward强制正向应用patch    --ignore-whitespace忽略行尾空格   --no-backup-if-mismatch不回滚不备份
patch -p1 --forward --ignore-whitespace --no-backup-if-mismatch < test_patch/test_27163.patch
可以解决代码行少量空格差异导致的上下文不匹配(包括行尾空格等问题trailing whitespace)
6.编译那一套 build  cmake  make -j$(nproc)
7.运行 core 模块的指定测试用例    ./bin/opencv_test_core --gtest_filter=Core_Arithm.mul_overflow_28557  #FAILED
8.应用测试补丁，  重新编译（仅编译修改的文件，速度很快）————不用重新cmake,直接make -j$(nproc)
9.测试完成后，恢复到仓库的主分支并清理，
cd ..  #回到源码根目录  git checkout -- .  #放弃所有未提交的本地修改（谨慎！不可逆）
git checkout master  #切换回主分支（如 main/master）  rm test_28579.patch core_28579.patch  #删除临时创建的 patch 文件
10.丰富dataset.json
(1)根据TEST扎到解决的issues编号，写入json;
(2)在json中写入函数名称，起止行号;
(3)在json中写入file_path;
(4)在json中写入docstring，包括issue中的问题描述和pr中的回复;
(5)在json中写入版本号，在对应的issue

{"url": "https://api.github.com/repos/opencv/opencv/pulls/28519", "id": 3270522208, "node_id": "PR_kwDOAE3xU87C8DVg", "html_url": "https://github.com/opencv/opencv/pull/28519", "diff_url": "https://github.com/opencv/opencv/pull/28519.diff", "patch_url": "https://github.com/opencv/opencv/pull/28519.patch", "issue_url": "https://api.github.com/repos/opencv/opencv/issues/28519", "number": 28519, "state": "closed", "locked": false, "title": "imgcodecs(webp): improve IMWRITE_WEBP_LOSSLESS_MODE to support exact lossless compression", "user": {"login": "Kumataro", "id": 20098404, "node_id": "MDQ6VXNlcjIwMDk4NDA0", "avatar_url": "https://avatars.githubusercontent.com/u/20098404?v=4", "gravatar_id": "", "url": "https://api.github.com/users/Kumataro", "html_url": "https://github.com/Kumataro", "followers_url": "https://api.github.com/users/Kumataro/followers", "following_url": "https://api.github.com/users/Kumataro/following{/other_user}", "gists_url": "https://api.github.com/users/Kumataro/gists{/gist_id}", "starred_url": "https://api.github.com/users/Kumataro/starred{/owner}{/repo}", "subscriptions_url": "https://api.github.com/users/Kumataro/subscriptions", "organizations_url": "https://api.github.com/users/Kumataro/orgs", "repos_url": "https://api.github.com/users/Kumataro/repos", "events_url": "https://api.github.com/users/Kumataro/events{/privacy}", "received_events_url": "https://api.github.com/users/Kumataro/received_events", "type": "User", "user_view_type": "public", "site_admin": false}, "body": "Close #28503 \r\n\r\nAdd IMWRITE_WEBP_LOSSLESS_MODE enum to control lossless strategy:\r\n- IMWRITE_WEBP_LOSSLESS_OFF: Lossy compression.\r\n- IMWRITE_WEBP_LOSSLESS_ON:  Optimize/drop color in transparent pixels.\r\n- IMWRITE_WEBP_LOSSLESS_PRESERVE_COLOR: Preserve color in transparent pixels.\r\n\r\nNote: Currently limited to still images; animated WebP support is deferred per YAGNI.\r\n\r\n### Pull Request Readiness Checklist\r\n\r\nSee details at https://github.com/opencv/opencv/wiki/How_to_contribute#making-a-good-pull-request\r\n\r\n- [x] I agree to contribute to the project under Apache 2 License.\r\n- [x] To the best of my knowledge, the proposed patch is not based on a code under GPL or another license that is incompatible with OpenCV\r\n- [x] The PR is proposed to the proper branch\r\n- [x] There is a reference to the original bug report and related work\r\n- [x] There is accuracy test, performance test and test data in opencv_extra repository, if applicable\r\n      Patch to opencv_extra has the same branch name.\r\n- [x] The feature is well documented and sample code can be built with the project CMake\r\n", "created_at": "2026-02-11T08:11:54Z", "updated_at": "2026-02-26T08:01:37Z", "closed_at": "2026-02-26T08:01:37Z", "merged_at": "2026-02-26T08:01:36Z", "merge_commit_sha": "6c374bebeece731190b2238a2cc831e0175aa0b0", "assignees": [{"login": "asmorkalov", "id": 2536374, "node_id": "MDQ6VXNlcjI1MzYzNzQ=", "avatar_url": "https://avatars.githubusercontent.com/u/2536374?v=4", "gravatar_id": "", "url": "https://api.github.com/users/asmorkalov", "html_url": "https://github.com/asmorkalov", "followers_url": "https://api.github.com/users/asmorkalov/followers", "following_url": "https://api.github.com/users/asmorkalov/following{/other_user}", "gists_url": "https://api.github.com/users/asmorkalov/gists{/gist_id}", "starred_url": "https://api.github.com/users/asmorkalov/starred{/owner}{/repo}", "subscriptions_url": "https://api.github.com/users/asmorkalov/subscriptions", "organizations_url": "https://api.github.com/users/asmorkalov/orgs", "repos_url": "https://api.github.com/users/asmorkalov/repos", "events_url": "https://api.github.com/users/asmorkalov/events{/privacy}", "received_events_url": "https://api.github.com/users/asmorkalov/received_events", "type": "User", "user_view_type": "public", "site_admin": false}], "requested_reviewers": [], "requested_teams": [], "labels": [{"id": 241028160, "node_id": "MDU6TGFiZWwyNDEwMjgxNjA=", "url": "https://api.github.com/repos/opencv/opencv/labels/category:%20imgcodecs", "name": "category: imgcodecs", "color": "ededed", "default": false, "description": {}}], "milestone": {"url": "https://api.github.com/repos/opencv/opencv/milestones/62", "html_url": "https://github.com/opencv/opencv/milestone/62", "labels_url": "https://api.github.com/repos/opencv/opencv/milestones/62/labels", "id": 14079887, "node_id": "MI_kwDOAE3xU84A1teP", "number": 62, "title": "4.14.0", "description": "", "creator": {"login": "asmorkalov", "id": 2536374, "node_id": "MDQ6VXNlcjI1MzYzNzQ=", "avatar_url": "https://avatars.githubusercontent.com/u/2536374?v=4", "gravatar_id": "", "url": "https://api.github.com/users/asmorkalov", "html_url": "https://github.com/asmorkalov", "followers_url": "https://api.github.com/users/asmorkalov/followers", "following_url": "https://api.github.com/users/asmorkalov/following{/other_user}", "gists_url": "https://api.github.com/users/asmorkalov/gists{/gist_id}", "starred_url": "https://api.github.com/users/asmorkalov/starred{/owner}{/repo}", "subscriptions_url": "https://api.github.com/users/asmorkalov/subscriptions", "organizations_url": "https://api.github.com/users/asmorkalov/orgs", "repos_url": "https://api.github.com/users/asmorkalov/repos", "events_url": "https://api.github.com/users/asmorkalov/events{/privacy}", "received_events_url": "https://api.github.com/users/asmorkalov/received_events", "type": "User", "user_view_type": "public", "site_admin": false}, "open_issues": 120, "closed_issues": 105, "state": "open", "created_at": "2025-11-08T11:11:53Z", "updated_at": "2026-03-12T10:17:07Z", "due_on": {}, "closed_at": {}}, "draft": false, "commits_url": "https://api.github.com/repos/opencv/opencv/pulls/28519/commits", "review_comments_url": "https://api.github.com/repos/opencv/opencv/pulls/28519/comments", "review_comment_url": "https://api.github.com/repos/opencv/opencv/pulls/comments{/number}", "comments_url": "https://api.github.com/repos/opencv/opencv/issues/28519/comments", "statuses_url": "https://api.github.com/repos/opencv/opencv/statuses/6463a65ec3de23419d314f6c516c35f3fc1089da", "head": {"label": "Kumataro:fix28503", "ref": "fix28503", "sha": "6463a65ec3de23419d314f6c516c35f3fc1089da", "user": {"login": "Kumataro", "id": 20098404, "node_id": "MDQ6VXNlcjIwMDk4NDA0", "avatar_url": "https://avatars.githubusercontent.com/u/20098404?v=4", "gravatar_id": "", "url": "https://api.github.com/users/Kumataro", "html_url": "https://github.com/Kumataro", "followers_url": "https://api.github.com/users/Kumataro/followers", "following_url": "https://api.github.com/users/Kumataro/following{/other_user}", "gists_url": "https://api.github.com/users/Kumataro/gists{/gist_id}", "starred_url": "https://api.github.com/users/Kumataro/starred{/owner}{/repo}", "subscriptions_url": "https://api.github.com/users/Kumataro/subscriptions", "organizations_url": "https://api.github.com/users/Kumataro/orgs", "repos_url": "https://api.github.com/users/Kumataro/repos", "events_url": "https://api.github.com/users/Kumataro/events{/privacy}", "received_events_url": "https://api.github.com/users/Kumataro/received_events", "type": "User", "user_view_type": "public", "site_admin": false}, "repo": {"id": 160002017, "node_id": "MDEwOlJlcG9zaXRvcnkxNjAwMDIwMTc=", "name": "opencv", "full_name": "Kumataro/opencv", "private": false, "owner": {"login": "Kumataro", "id": 20098404, "node_id": "MDQ6VXNlcjIwMDk4NDA0", "avatar_url": "https://avatars.githubusercontent.com/u/20098404?v=4", "gravatar_id": "", "url": "https://api.github.com/users/Kumataro", "html_url": "https://github.com/Kumataro", "followers_url": "https://api.github.com/users/Kumataro/followers", "following_url": "https://api.github.com/users/Kumataro/following{/other_user}", "gists_url": "https://api.github.com/users/Kumataro/gists{/gist_id}", "starred_url": "https://api.github.com/users/Kumataro/starred{/owner}{/repo}", "subscriptions_url": "https://api.github.com/users/Kumataro/subscriptions", "organizations_url": "https://api.github.com/users/Kumataro/orgs", "repos_url": "https://api.github.com/users/Kumataro/repos", "events_url": "https://api.github.com/users/Kumataro/events{/privacy}", "received_events_url": "https://api.github.com/users/Kumataro/received_events", "type": "User", "user_view_type": "public", "site_admin": false}, "html_url": "https://github.com/Kumataro/opencv", "description": "Open Source Computer Vision Library", "fork": true, "url": "https://api.github.com/repos/Kumataro/opencv", "forks_url": "https://api.github.com/repos/Kumataro/opencv/forks", "keys_url": "https://api.github.com/repos/Kumataro/opencv/keys{/key_id}", "collaborators_url": "https://api.github.com/repos/Kumataro/opencv/collaborators{/collaborator}", "teams_url": "https://api.github.com/repos/Kumataro/opencv/teams", "hooks_url": "https://api.github.com/repos/Kumataro/opencv/hooks", "issue_events_url": "https://api.github.com/repos/Kumataro/opencv/issues/events{/number}", "events_url": "https://api.github.com/repos/Kumataro/opencv/events", "assignees_url": "https://api.github.com/repos/Kumataro/opencv/assignees{/user}", "branches_url": "https://api.github.com/repos/Kumataro/opencv/branches{/branch}", "tags_url": "https://api.github.com/repos/Kumataro/opencv/tags", "blobs_url": "https://api.github.com/repos/Kumataro/opencv/git/blobs{/sha}", "git_tags_url": "https://api.github.com/repos/Kumataro/opencv/git/tags{/sha}", "git_refs_url": "https://api.github.com/repos/Kumataro/opencv/git/refs{/sha}", "trees_url": "https://api.github.com/repos/Kumataro/opencv/git/trees{/sha}", "statuses_url": "https://api.github.com/repos/Kumataro/opencv/statuses/{sha}", "languages_url": "https://api.github.com/repos/Kumataro/opencv/languages", "stargazers_url": "https://api.github.com/repos/Kumataro/opencv/stargazers", "contributors_url": "https://api.github.com/repos/Kumataro/opencv/contributors", "subscribers_url": "https://api.github.com/repos/Kumataro/opencv/subscribers", "subscription_url": "https://api.github.com/repos/Kumataro/opencv/subscription", "commits_url": "https://api.github.com/repos/Kumataro/opencv/commits{/sha}", "git_commits_url": "https://api.github.com/repos/Kumataro/opencv/git/commits{/sha}", "comments_url": "https://api.github.com/repos/Kumataro/opencv/comments{/number}", "issue_comment_url": "https://api.github.com/repos/Kumataro/opencv/issues/comments{/number}", "contents_url": "https://api.github.com/repos/Kumataro/opencv/contents/{+path}", "compare_url": "https://api.github.com/repos/Kumataro/opencv/compare/{base}...{head}", "merges_url": "https://api.github.com/repos/Kumataro/opencv/merges", "archive_url": "https://api.github.com/repos/Kumataro/opencv/{archive_format}{/ref}", "downloads_url": "https://api.github.com/repos/Kumataro/opencv/downloads", "issues_url": "https://api.github.com/repos/Kumataro/opencv/issues{/number}", "pulls_url": "https://api.github.com/repos/Kumataro/opencv/pulls{/number}", "milestones_url": "https://api.github.com/repos/Kumataro/opencv/milestones{/number}", "notifications_url": "https://api.github.com/repos/Kumataro/opencv/notifications{?since,all,participating}", "labels_url": "https://api.github.com/repos/Kumataro/opencv/labels{/name}", "releases_url": "https://api.github.com/repos/Kumataro/opencv/releases{/id}", "deployments_url": "https://api.github.com/repos/Kumataro/opencv/deployments", "created_at": "2018-12-02T01:09:48Z", "updated_at": "2025-12-05T23:30:51Z", "pushed_at": "2026-03-07T20:56:26Z", "git_url": "git://github.com/Kumataro/opencv.git", "ssh_url": "git@github.com:Kumataro/opencv.git", "clone_url": "https://github.com/Kumataro/opencv.git", "svn_url": "https://github.com/Kumataro/opencv", "homepage": "https://opencv.org", "size": 554056, "stargazers_count": 1, "watchers_count": 1, "language": "C++", "has_issues": false, "has_projects": true, "has_downloads": true, "has_wiki": true, "has_pages": false, "has_discussions": false, "forks_count": 0, "mirror_url": {}, "archived": false, "disabled": false, "open_issues_count": 0, "license": {"key": "apache-2.0", "name": "Apache License 2.0", "spdx_id": "Apache-2.0", "url": "https://api.github.com/licenses/apache-2.0", "node_id": "MDc6TGljZW5zZTI="}, "allow_forking": true, "is_template": false, "web_commit_signoff_required": false, "has_pull_requests": true, "pull_request_creation_policy": "all", "topics": [], "visibility": "public", "forks": 0, "open_issues": 0, "watchers": 1, "default_branch": "master"}}, "base": {"label": "opencv:4.x", "ref": "4.x", "sha": "95be2f2af8d70c1fa703192d9d338c53323b24a1", "user": {"login": "opencv", "id": 5009934, "node_id": "MDEyOk9yZ2FuaXphdGlvbjUwMDk5MzQ=", "avatar_url": "https://avatars.githubusercontent.com/u/5009934?v=4", "gravatar_id": "", "url": "https://api.github.com/users/opencv", "html_url": "https://github.com/opencv", "followers_url": "https://api.github.com/users/opencv/followers", "following_url": "https://api.github.com/users/opencv/following{/other_user}", "gists_url": "https://api.github.com/users/opencv/gists{/gist_id}", "starred_url": "https://api.github.com/users/opencv/starred{/owner}{/repo}", "subscriptions_url": "https://api.github.com/users/opencv/subscriptions", "organizations_url": "https://api.github.com/users/opencv/orgs", "repos_url": "https://api.github.com/users/opencv/repos", "events_url": "https://api.github.com/users/opencv/events{/privacy}", "received_events_url": "https://api.github.com/users/opencv/received_events", "type": "Organization", "user_view_type": "public", "site_admin": false}, "repo": {"id": 5108051, "node_id": "MDEwOlJlcG9zaXRvcnk1MTA4MDUx", "name": "opencv", "full_name": "opencv/opencv", "private": false, "owner": {"login": "opencv", "id": 5009934, "node_id": "MDEyOk9yZ2FuaXphdGlvbjUwMDk5MzQ=", "avatar_url": "https://avatars.githubusercontent.com/u/5009934?v=4", "gravatar_id": "", "url": "https://api.github.com/users/opencv", "html_url": "https://github.com/opencv", "followers_url": "https://api.github.com/users/opencv/followers", "following_url": "https://api.github.com/users/opencv/following{/other_user}", "gists_url": "https://api.github.com/users/opencv/gists{/gist_id}", "starred_url": "https://api.github.com/users/opencv/starred{/owner}{/repo}", "subscriptions_url": "https://api.github.com/users/opencv/subscriptions", "organizations_url": "https://api.github.com/users/opencv/orgs", "repos_url": "https://api.github.com/users/opencv/repos", "events_url": "https://api.github.com/users/opencv/events{/privacy}", "received_events_url": "https://api.github.com/users/opencv/received_events", "type": "Organization", "user_view_type": "public", "site_admin": false}, "html_url": "https://github.com/opencv/opencv", "description": "Open Source Computer Vision Library", "fork": false, "url": "https://api.github.com/repos/opencv/opencv", "forks_url": "https://api.github.com/repos/opencv/opencv/forks", "keys_url": "https://api.github.com/repos/opencv/opencv/keys{/key_id}", "collaborators_url": "https://api.github.com/repos/opencv/opencv/collaborators{/collaborator}", "teams_url": "https://api.github.com/repos/opencv/opencv/teams", "hooks_url": "https://api.github.com/repos/opencv/opencv/hooks", "issue_events_url": "https://api.github.com/repos/opencv/opencv/issues/events{/number}", "events_url": "https://api.github.com/repos/opencv/opencv/events", "assignees_url": "https://api.github.com/repos/opencv/opencv/assignees{/user}", "branches_url": "https://api.github.com/repos/opencv/opencv/branches{/branch}", "tags_url": "https://api.github.com/repos/opencv/opencv/tags", "blobs_url": "https://api.github.com/repos/opencv/opencv/git/blobs{/sha}", "git_tags_url": "https://api.github.com/repos/opencv/opencv/git/tags{/sha}", "git_refs_url": "https://api.github.com/repos/opencv/opencv/git/refs{/sha}", "trees_url": "https://api.github.com/repos/opencv/opencv/git/trees{/sha}", "statuses_url": "https://api.github.com/repos/opencv/opencv/statuses/{sha}", "languages_url": "https://api.github.com/repos/opencv/opencv/languages", "stargazers_url": "https://api.github.com/repos/opencv/opencv/stargazers", "contributors_url": "https://api.github.com/repos/opencv/opencv/contributors", "subscribers_url": "https://api.github.com/repos/opencv/opencv/subscribers", "subscription_url": "https://api.github.com/repos/opencv/opencv/subscription", "commits_url": "https://api.github.com/repos/opencv/opencv/commits{/sha}", "git_commits_url": "https://api.github.com/repos/opencv/opencv/git/commits{/sha}", "comments_url": "https://api.github.com/repos/opencv/opencv/comments{/number}", "issue_comment_url": "https://api.github.com/repos/opencv/opencv/issues/comments{/number}", "contents_url": "https://api.github.com/repos/opencv/opencv/contents/{+path}", "compare_url": "https://api.github.com/repos/opencv/opencv/compare/{base}...{head}", "merges_url": "https://api.github.com/repos/opencv/opencv/merges", "archive_url": "https://api.github.com/repos/opencv/opencv/{archive_format}{/ref}", "downloads_url": "https://api.github.com/repos/opencv/opencv/downloads", "issues_url": "https://api.github.com/repos/opencv/opencv/issues{/number}", "pulls_url": "https://api.github.com/repos/opencv/opencv/pulls{/number}", "milestones_url": "https://api.github.com/repos/opencv/opencv/milestones{/number}", "notifications_url": "https://api.github.com/repos/opencv/opencv/notifications{?since,all,participating}", "labels_url": "https://api.github.com/repos/opencv/opencv/labels{/name}", "releases_url": "https://api.github.com/repos/opencv/opencv/releases{/id}", "deployments_url": "https://api.github.com/repos/opencv/opencv/deployments", "created_at": "2012-07-19T09:40:17Z", "updated_at": "2026-03-13T00:54:56Z", "pushed_at": "2026-03-13T00:03:40Z", "git_url": "git://github.com/opencv/opencv.git", "ssh_url": "git@github.com:opencv/opencv.git", "clone_url": "https://github.com/opencv/opencv.git", "svn_url": "https://github.com/opencv/opencv", "homepage": "https://opencv.org", "size": 554194, "stargazers_count": 86563, "watchers_count": 86563, "language": "C++", "has_issues": true, "has_projects": true, "has_downloads": true, "has_wiki": true, "has_pages": false, "has_discussions": true, "forks_count": 56550, "mirror_url": {}, "archived": false, "disabled": false, "open_issues_count": 2743, "license": {"key": "apache-2.0", "name": "Apache License 2.0", "spdx_id": "Apache-2.0", "url": "https://api.github.com/licenses/apache-2.0", "node_id": "MDc6TGljZW5zZTI="}, "allow_forking": true, "is_template": false, "web_commit_signoff_required": false, "has_pull_requests": true, "pull_request_creation_policy": "all", "topics": ["c-plus-plus", "computer-vision", "deep-learning", "image-processing", "opencv"], "visibility": "public", "forks": 56550, "open_issues": 2743, "watchers": 86563, "default_branch": "4.x"}}, "_links": {"self": {"href": "https://api.github.com/repos/opencv/opencv/pulls/28519"}, "html": {"href": "https://github.com/opencv/opencv/pull/28519"}, "issue": {"href": "https://api.github.com/repos/opencv/opencv/issues/28519"}, "comments": {"href": "https://api.github.com/repos/opencv/opencv/issues/28519/comments"}, "review_comments": {"href": "https://api.github.com/repos/opencv/opencv/pulls/28519/comments"}, "review_comment": {"href": "https://api.github.com/repos/opencv/opencv/pulls/comments{/number}"}, "commits": {"href": "https://api.github.com/repos/opencv/opencv/pulls/28519/commits"}, "statuses": {"href": "https://api.github.com/repos/opencv/opencv/statuses/6463a65ec3de23419d314f6c516c35f3fc1089da"}}, "author_association": "CONTRIBUTOR", "auto_merge": {}, "assignee": {"login": "asmorkalov", "id": 2536374, "node_id": "MDQ6VXNlcjI1MzYzNzQ=", "avatar_url": "https://avatars.githubusercontent.com/u/2536374?v=4", "gravatar_id": "", "url": "https://api.github.com/users/asmorkalov", "html_url": "https://github.com/asmorkalov", "followers_url": "https://api.github.com/users/asmorkalov/followers", "following_url": "https://api.github.com/users/asmorkalov/following{/other_user}", "gists_url": "https://api.github.com/users/asmorkalov/gists{/gist_id}", "starred_url": "https://api.github.com/users/asmorkalov/starred{/owner}{/repo}", "subscriptions_url": "https://api.github.com/users/asmorkalov/subscriptions", "organizations_url": "https://api.github.com/users/asmorkalov/orgs", "repos_url": "https://api.github.com/users/asmorkalov/repos", "events_url": "https://api.github.com/users/asmorkalov/events{/privacy}", "received_events_url": "https://api.github.com/users/asmorkalov/received_events", "type": "User", "user_view_type": "public", "site_admin": false}, "active_lock_reason": {}, "merged": true, "mergeable": {}, "rebaseable": {}, "mergeable_state": "unknown", "merged_by": {"login": "asmorkalov", "id": 2536374, "node_id": "MDQ6VXNlcjI1MzYzNzQ=", "avatar_url": "https://avatars.githubusercontent.com/u/2536374?v=4", "gravatar_id": "", "url": "https://api.github.com/users/asmorkalov", "html_url": "https://github.com/asmorkalov", "followers_url": "https://api.github.com/users/asmorkalov/followers", "following_url": "https://api.github.com/users/asmorkalov/following{/other_user}", "gists_url": "https://api.github.com/users/asmorkalov/gists{/gist_id}", "starred_url": "https://api.github.com/users/asmorkalov/starred{/owner}{/repo}", "subscriptions_url": "https://api.github.com/users/asmorkalov/subscriptions", "organizations_url": "https://api.github.com/users/asmorkalov/orgs", "repos_url": "https://api.github.com/users/asmorkalov/repos", "events_url": "https://api.github.com/users/asmorkalov/events{/privacy}", "received_events_url": "https://api.github.com/users/asmorkalov/received_events", "type": "User", "user_view_type": "public", "site_admin": false}, "comments": 0, "review_comments": 0, "maintainer_can_modify": false, "commits": 3, "additions": 285, "deletions": 23, "changed_files": 3}


常用命令：
1.针对生成某一个测试框架编译  make -j$(nproc) opencv_test_features2d
2.检查CMakeCache.txt里面是否加了某个选项  grep "HAVE_GPEGXL" CMakeCache.txt
3.
"""
import json
import os
import logging
from typing import Dict, List
import re

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger("patch_manager")

def apply_patch(patch: str, patch_type: str, patch_number: str):
    if patch is None:
        logger.error(f"Error:{patch_number} can't find {patch_type}.patch")
        return

    try:
        # 修复2：安全处理JSON反转义，先清理控制字符
        # 步骤1：转义JSON不支持的控制字符（\u0000-\u001f）
        # 保留常见的换行/回车/制表符，其他控制字符替换为空
        cleaned_patch = re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', '', patch)

        # 步骤2：安全的JSON反转义（避免直接包裹双引号的坑）
        # 先用json.dumps把字符串转成合法JSON字符串，再用json.loads反转义
        json_safe_patch = json.dumps(cleaned_patch)
        restored_patch = json.loads(json_safe_patch)

        # 步骤3：特殊字符兜底处理（保持原有逻辑）
        restored_patch = restored_patch.replace("\\f$", "\f$").replace("\u00b2", "²").replace("\ufffd", "²")
    except Exception as e:
        # 如果反转义失败（比如Patch本身不是JSON转义的），用原始Patch
        logger.warning(f"[{patch_type}_{patch_number}] 反转义Patch失败，使用原始内容: {e}")
        restored_patch = patch

    patch_path = os.path.join(f"/home/ddx1231/HumanEvoCpp/Testbed/opencv__opencv",f"{patch_type}_patch",f"{patch_type}_{patch_number}.patch")

    # 关键：写入的是restored_patch（还原后的），不是原始patch
    with open(patch_path, "w", encoding="utf-8") as f:
        f.write(restored_patch)

def get_instances(instance_path: str) -> List:
    """
    Get task instances from given path

    Args:
        instance_path (str): Path to task instances
    Returns:
        task_instances (list): List of task instances
    """
    if any([instance_path.endswith(x) for x in [".jsonl", ".jsonl.all"]]):
        task_instances = list()
        with open(instance_path) as f:
            for line in f.readlines():
                task_instances.append(json.loads(line))
        return task_instances

    with open(instance_path) as f:
        task_instances = json.load(f)
    return task_instances

def main():
    path_instances = f"./evo_aware/opencv__opencv/dataset_premi.jsonl"
    task_instances = get_instances(path_instances)

    for instance in task_instances:
        apply_patch(instance['patch'], "core", instance["pull_number"])
        apply_patch(instance["test_patch"], "test", instance["pull_number"])

if __name__ == "__main__":
    main()


