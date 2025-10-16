#!/usr/bin/env python3
import subprocess
import os

# Change to the project directory
os.chdir(r'C:\Users\mamut\OneDrive\Desktop\Python Library project\Library-management-system')

# Check git status
print("Checking git status...")
result = subprocess.run(['git', 'status', '--porcelain'], capture_output=True, text=True)
print(f"Git status: {result.stdout.strip()}")

# If there are changes, commit them
if result.stdout.strip():
    print("Committing changes...")
    subprocess.run(['git', 'add', '.'], check=True)
    subprocess.run(['git', 'commit', '-m', 'cleanup: remove static assets and git config files'], check=True)
    print("Changes committed successfully!")

# Push to GitHub
print("Pushing to GitHub...")
subprocess.run(['git', 'push', 'origin', 'main'], check=True)
print("Successfully pushed to GitHub!")
