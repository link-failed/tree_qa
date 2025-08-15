import json
import os
from azure_llm_client import call_azure_llm

def generate_base_task_and_solution(index):
    """Generate a simple task and solution for the e-commerce dataset"""
    
    # Read the data description
    with open(f'../dataset/{index}/data_description.json', 'r') as f:
        data_desc = json.load(f)
    
    # Create prompt for task generation
    prompt = f"""
Based on the following e-commerce dataset description, create a simple data analysis task:

Complete Dataset Description:
{json.dumps(data_desc, indent=2)}

Please create a simple task that involves basic data analysis (like counting, filtering, or basic aggregation) that can be solved in a few lines of Python code. The task should be practical and relevant to e-commerce analysis.

Format your response as:
TASK: [Brief task description]
SOLUTION: [Python code to solve the task]
The path for all files are "../dataset/{index}/filename".
Keep the solution under 10 lines of code and use pandas for data manipulation.
"""
    
    # Call Azure LLM to generate task and solution
    response = call_azure_llm(prompt)
    
    # Parse the response
    lines = response.strip().split('\n')
    task_content = ""
    solution_code = ""
    
    in_solution = False
    for line in lines:
        if line.startswith('TASK:'):
            task_content = line.replace('TASK:', '').strip()
        elif line.startswith('SOLUTION:'):
            in_solution = True
            continue
        elif in_solution and line.strip():
            solution_code += line + '\n'
    
    # Update tasks.json
    tasks_file = '../tasks.json'
    try:
        with open(tasks_file, 'r') as f:
            tasks = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        tasks = {}
    
    tasks[f"{index}-1"] = task_content
    
    with open(tasks_file, 'w') as f:
        json.dump(tasks, f, indent=2)
    
    # Create solution directory and file
    solution_dir = f'../solution/{index}'
    os.makedirs(solution_dir, exist_ok=True)
    
    with open(f'{solution_dir}/{index}-1.py', 'w') as f:
        f.write(solution_code.strip())
    
    print(f"Task generated: {task_content}")
    print(f"Solution saved to: {solution_dir}/{index}-1.py")
    print(f"Tasks.json updated with task {index}-1")

if __name__ == "__main__":
    generate_base_task_and_solution(1)