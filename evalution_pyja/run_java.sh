# python run_eval.py \
#     --instances_path "../HumanEvo/HumanEvo_Python.json" \
#     --log_dir "./log" \
#     --num_workers 1 \
#     --path_conda "/home/asus/miniconda3" \
#     --testbed "./testbed_py" \
#     --language "python" \
#     --timeout 1800 \
#     --verbose
# python run_eval_java.py \
#     --instances_path "../HumanEvo/HumanEvo_Java_test.json" \
#     --log_dir "./log_Java_test" \
#     --num_workers 1 \
#     --path_conda "/home/asus/miniconda3" \
#     --testbed "./testbed_java" \
#     --language "java" \
#     --timeout 1800 \
#     --verbose
python run_eval_java_multi_results_1.py \
    --instances_path "../HumanEvo/Human_Java_test_gold.json" \
    --output_root "./log_Java_multi" \
    --num_workers 1 \
    --path_conda "/home/asus/miniconda3" \
    --testbed "./testbed_java" \
    --timeout 1800 \
    --verbose