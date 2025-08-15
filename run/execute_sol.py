# This script executes each solution file and appends the result as a comment at the end of the file

import os
import glob
import subprocess
import json

def run_and_append_result(py_file):
    # Run the solution file and capture output
    try:
        result = subprocess.run([
            'python', py_file
        ], capture_output=True, text=True, check=True)
        output = result.stdout.strip()
    except subprocess.CalledProcessError as e:
        output = f"[ERROR] {e.stderr.strip()}"
    # Append output as a comment
    with open(py_file, 'a', encoding='utf-8') as f:
        f.write('\n# --- solution output ---\n')
        for line in output.splitlines():
            f.write(f"# {line}\n")
    return output

def main():
    # Find all solution files matching solution/*/*.py
    solution_files = glob.glob(os.path.join('..', 'solution', '*', '*.py'))
    results = {}
    for py_file in solution_files:
        output = run_and_append_result(py_file)
        # Parse index and int-int from the path: solution/index/int-int.py
        parts = os.path.normpath(py_file).split(os.sep)
        # parts[-3]: solution, parts[-2]: index, parts[-1]: int-int.py
        if len(parts) >= 3:
            solution = parts[-3]
            index = parts[-2]
            intint = parts[-1]
            results.setdefault(solution, {}).setdefault(index, {})[intint] = output
    # Save all outputs to ../solution/solution.json
    json_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'solution', 'output.json')
    with open(json_path, 'w', encoding='utf-8') as jf:
        json.dump(results, jf, indent=2, ensure_ascii=False)

if __name__ == '__main__':
    main()
