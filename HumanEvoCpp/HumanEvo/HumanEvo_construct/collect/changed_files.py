import os
import json
from utils import Repo
from typing import List, Dict
import requests
import time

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

def check_changed_files(PR: Dict) -> bool:
    url = PR["url"]
    headers = {
        "Authorization": ("token " + __import__("os").environ["GITHUB_TOKEN"]),  # 替换成你的Token
        "Accept": "application/vnd.github.v3+json"
    }
    response = requests.get(url, headers = headers, timeout = 10)
    #response = requests.get("https://api.github.com/rate_limit", headers=headers, timeout=10)
    if response.status_code == 200:
        """
        limit_info = response.json()
        print("当前限流额度：", limit_info["rate"]["limit"])  # 正常认证后应为5000，未生效则为60
        print("剩余请求次数：", limit_info["rate"]["remaining"])
        print("重置时间（秒后）：", limit_info["rate"]["reset"] - int(time.time()))
        return"""

        changed_files = response.json().get("changed_files")
        if 1 < changed_files < 6:
            return True
        else:
            return False
    else:
        print(f"Fail to request PR: {response.status_code}")
        return False

if __name__ == "__main__":
    cur_dir = os.getcwd()
    path_file = os.path.join(cur_dir, "evo_aware/opencv__opencv/PRs.jsonl")
    output = os.path.join(cur_dir, "evo_aware/opencv__opencv/PRs_2_5.jsonl")
    prs = get_instances(path_file)
    num = 0
    #check_changed_files(prs[0])

    with open(output, "w") as f:
        for pr in prs:
            if check_changed_files(pr):
                num += 1
                print(f"{num} is over")
                print(json.dumps(pr), end = "\n", flush = True, file = f)
                if num == 500:
                    break


