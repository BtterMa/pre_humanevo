python get_versions_python.py \
    --instances_path "../evolving_aware/tempdata/pytest-dev_pytest_metadata_output.jsonl" \
    --retrieval_method build \
    --num_workers 1 \
    --output_dir "../evolving_aware/tempdata/"  \
    --path_conda  "path/to/conda/"   \
    --testbed "./Testbed">> version_info.txt 2>&1


python get_versions1.py \
    --instances_path "../collect/tempdata/javaparser_PRs_out.jsonl" \
    --retrieval_method github \
    --num_workers 1 \
    --output_dir "../collect/tempdata/"