#!/usr/bin/env python3
"""
Script to commit and push code to GitHub repository
"""
import subprocess
import os
import sys

def run_command(cmd, cwd=None):
    """Run a shell command and return the result"""
    try:
        result = subprocess.run(
            cmd,
            cwd=cwd,
            shell=True,
            capture_output=True,
            text=True
        )
        if result.stdout:
            print(result.stdout)
        if result.stderr:
            print(result.stderr, file=sys.stderr)
        return result.returncode
    except Exception as e:
        print(f"Error running command: {e}")
        return 1

def main():
    repo_dir = r"c:\Playwright_Python\Advance session_Playwright_2026\APItesting_2026"
    repo_url = "https://github.com/prasanasahoo001/June_Playwright_pythn-2026.git"
    
    os.chdir(repo_dir)
    
    commands = [
        "git init",
        "git config user.name prasanasahoo001",
        'git config user.email prasanasahoo001@gmail.com',
        "git add .",
        f'git remote add origin {repo_url}',
        'git commit -m "Initial commit: API testing project"',
        "git branch -M main",
        "git push -u origin main"
    ]
    
    for cmd in commands:
        print(f"\n>>> Running: {cmd}")
        ret = run_command(cmd, cwd=repo_dir)
        if ret != 0 and "already exists" not in cmd.lower():
            print(f"Warning: Command failed with return code {ret}")

if __name__ == "__main__":
    main()
