import os
import json
from pathlib import Path

def generate_tasks_json():
    """
    Generate tasks.json based on actual dataset directory structure.
    For each dataset ID, create task_ids where:
    - width (first number) ranges from 1 to number of data files in that dataset
    - depth (second number) ranges from 1 to 5 (configurable)
    """
    
    # Configuration
    dataset_base_path = Path("dataset")
    max_depth = 5  # Maximum depth for each width
    
    tasks = {}
    
    # Check if dataset directory exists
    if not dataset_base_path.exists():
        print(f"Warning: {dataset_base_path} directory not found")
        return tasks
    
    # Iterate through dataset directories
    for dataset_dir in sorted(dataset_base_path.iterdir()):
        if dataset_dir.is_dir() and dataset_dir.name.isdigit():
            dataset_id = dataset_dir.name
            
            # Count data files in the dataset directory
            data_files = []
            for file_path in dataset_dir.iterdir():
                if file_path.is_file() and file_path.suffix.lower() in ['.csv', '.json', '.xlsx', '.txt']:
                    data_files.append(file_path.name)
            
            file_count = len(data_files)
            print(f"Dataset {dataset_id}: Found {file_count} data files: {data_files}")
            
            # Generate task IDs for this dataset
            tasks[dataset_id] = {}
            
            # Width ranges from 1 to number of data files
            for width in range(1, file_count + 1):
                # Depth ranges from 1 to max_depth
                for depth in range(1, max_depth + 1):
                    task_id = f"{width}-{depth}"
                    tasks[dataset_id][task_id] = {}
    
    return tasks

def main():
    """Main function to generate and save tasks.json"""
    
    print("Scanning dataset directories...")
    tasks = generate_tasks_json()
    
    if not tasks:
        print("No valid dataset directories found. Exiting without creating tasks.json")
        return
    
    # Save to tasks.json
    output_file = "../tasks.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(tasks, f, indent=2, ensure_ascii=False)
    
    print(f"\nGenerated {output_file} with the following structure:")
    for dataset_id, task_dict in tasks.items():
        print(f"Dataset {dataset_id}: {len(task_dict)} tasks")
        print(f"  Task IDs: {list(task_dict.keys())}")
    
    print(f"\nFile saved: {output_file}")

if __name__ == "__main__":
    main()
