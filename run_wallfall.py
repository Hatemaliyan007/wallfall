import os
import subprocess

def run_tool(tool_folder, data_dir):
    print(f"Running {tool_folder}...")
    result = subprocess.run(["python3", f"{tool_folder}/main.py", data_dir])
    if result.returncode != 0:
        print(f"{tool_folder} failed.")
        exit(1)

def main():
    data_dir = os.path.join(os.path.dirname(__file__), "data")
    os.makedirs(data_dir, exist_ok=True)

    tools = [
        "TenantMapper",
        "IsoMapper",
        "IsoCheck",
        "IsoCore",
        "InputInspector",
        "AutoAudit",
        "DupSafe",
        "LogGuard",
        "RateLimitX",
        "WatchTower"
    ]

    for tool in tools:
        run_tool(tool, data_dir)

    print("All tools ran successfully!")

if __name__ == "__main__":
    main()
