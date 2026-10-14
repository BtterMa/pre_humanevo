
import argparse
import json
import logging
import os
from typing import Dict, Optional


from utils import Repo, extract_patches, extract_problem_statement_and_hints

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


def create_instance(repo: Repo, pull: Dict) -> Dict:
    """
    Create a single task instance from a pull request, where task instance is:

    {
        repo (str): owner/repo this task instance is from,
        pull_number (int): number of PR this task instance is from,
        base_commit (str): SHA of the base commit PR is based on,
        patch (str): reference solution as .patch (apply to base commit),
        test_patch (str): test suite as .patch (apply to base commit),
    }
    """
    patch, test_patch = extract_patches(pull, repo)
    #
    #problem_statement, hints = extract_problem_statement_and_hints(pull, repo)
    return {
        "instance_id": (repo.repo.full_name + "-" + str(pull["number"])).replace(
            "/", "__"
        ),
        "repo": repo.repo.full_name,
        "pull_number": pull["number"],
        "pr_link": pull["html_url"] + "/changes",
        #
        #"issue_numbers": pull["resolved_issues"],
        "base_commit": pull["base"]["sha"],
        "commit_sha": pull["merge_commit_sha"],
        "func_name": "",
        "file_path": "",
        "start_line": "",
        "end_line": "",
        "docstring": "",
        "patch": patch,
        "test_patch": test_patch,

        #"problem_statement": problem_statement,

        #"hints_text": hints,
        "created_at": pull["created_at"],
        "version": ""
    }


def is_valid_pull(pull: Dict) -> bool:
    """
    Check whether PR has an associated issue and is merged

    Args:
        pull (dict): pull request object
    Returns:
        bool: whether PR is valid
    """
    if pull["merged_at"] is None:
        return False
    # if "resolved_issues" not in pull or len(pull["resolved_issues"]) < 1:
    #     return False
    return True


def is_valid_instance(instance: Dict) -> bool:
    """
    Check whether task instance has all required fields for task instance creation

    Args:
        instance (dict): task instance object
    Returns:
        bool: whether task instance is valid
    """
    if instance["patch"] is None or instance["patch"] == "":
        return False
    # if instance["problem_statement"] is None or instance["problem_statement"] == "":
    #     return False
    return True


def has_test_patch(instance: Dict) -> bool:
    """
    Check whether task instance has a test suite

    Args:
        instance (dict): task instance object
    Returns:
        bool: whether task instance has a test suite
    """
    if instance["test_patch"] is None or instance["test_patch"].strip() == "":
        return False
    return True


def main(pr_file: str, output: str, token: Optional[str] = None):
    """
    Main thread for creating task instances from pull requests

    Args:
        pr_file (str): path to pull request JSONL file
        output (str): output file name
        token (str): GitHub token
    """
    if token is None:
        # Get GitHub token from environment variable if not provided
        token = os.environ["GITHUB_TOKEN"]

    def load_repo(repo_name):
        # Return repo object for a given repo name
        owner, repo = repo_name.split("/")
        return Repo(owner, repo, token=token)

    repos = dict()
    completed = 0
    with_tests = 0
    total_instances = 0
    all_output = output + ".all"
    seen_prs = set()
    prs = []
    import json
    with open(pr_file, 'r') as f:
        for line in f:
            prs.append(json.loads(line))
    ix = 0

    # Write to .all file for all PRs
    with open(all_output, "a") as all_output:
        # Write to output file for PRs with test suites
        with open(output, "a") as output:
            # for ix, line in enumerate(open(pr_file)):
            while ix < len(prs):
                print(ix)
                total_instances += 1
                # pull = json.loads(line)
                pull = prs[ix]
                if ix % 100 == 0:
                    logger.info(
                        f"[{pull['base']['repo']['full_name']}] ( Up to {ix} checked ) {completed} valid, {with_tests} with tests."
                    )
                # Construct instance fields
                instance_id = (
                    pull["base"]["repo"]["full_name"] + "-" + str(pull["number"])
                )
                instance_id = instance_id.replace("/", "__")
                print(instance_id)
                if instance_id in seen_prs:
                    print(f"跳过重复PR:{instance_id}")
                    #seen_prs -= {instance_id}
                    continue
                seen_prs.add(instance_id)
                if not is_valid_pull(pull):
                    # Throw out invalid PRs
                    ix += 1
                    continue
                # Create task instance
                repo_name = pull["base"]["repo"]["full_name"]
                if repo_name not in repos:
                    repos[repo_name] = load_repo(repo_name)
                repo = repos[repo_name]
                instance = create_instance(repo, pull)
                if is_valid_instance(instance):
                    # If valid, write to .all output file
                    print(
                        json.dumps(instance), end="\n", flush=True, file=all_output
                    )  # write all instances to a separate file
                    completed += 1
                    if has_test_patch(instance):
                        # If has test suite, write to output file
                        print(json.dumps(instance), end="\n", flush=True, file=output)
                        with_tests += 1
                print('done')

                #input()
                #if ix >= 300:
                    #break
                ix += 1
    logger.info(
        f"Total instances: {total_instances}, completed: {completed}, with tests: {with_tests}"
    )
    logger.info(f"Didn't see {len(seen_prs)} instances previously recorded")
    logger.info("\n".join(sorted(seen_prs)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pr_file", type=str, help="Path to pull request JSONL file")
    parser.add_argument("output", type=str, help="Output file name")
    parser.add_argument("--token", type=str, help="GitHub token")
    args = parser.parse_args()
    main(**vars(args))