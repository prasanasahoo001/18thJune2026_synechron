#!/usr/bin/env python3
"""
Use GitHub API to create a repository and upload files via Python
"""
import os
import base64
import json
from urllib.request import Request, urlopen
from urllib.error import URLError

def get_github_token():
    """Get GitHub token from environment or user input"""
    token = os.environ.get('GITHUB_TOKEN')
    if not token:
        print("GitHub Personal Access Token not found.")
        print("Please set GITHUB_TOKEN environment variable or provide it now:")
        token = input("Enter your GitHub Personal Access Token: ").strip()
    return token

def upload_file_to_repo(owner, repo, file_path, branch='main'):
    """Upload a file to GitHub repository"""
    token = get_github_token()
    if not token:
        print("Error: No GitHub token provided")
        return False
    
    # Get relative path for the file
    repo_dir = r"c:\Playwright_Python\Advance session_Playwright_2026\APItesting_2026"
    rel_path = os.path.relpath(file_path, repo_dir).replace('\\', '/')
    
    with open(file_path, 'rb') as f:
        content = f.read()
    
    # Encode content to base64
    encoded_content = base64.b64encode(content).decode('utf-8')
    
    # Get file SHA if it exists (for updates)
    url = f"https://api.github.com/repos/{owner}/{repo}/contents/{rel_path}"
    
    try:
        req = Request(url)
        req.add_header('Authorization', f'token {token}')
        req.add_header('Accept', 'application/vnd.github.v3+json')
        
        try:
            urlopen(req)
            # File exists, get SHA
            response = urlopen(req)
            data = json.loads(response.read())
            sha = data.get('sha')
        except URLError:
            # File doesn't exist yet
            sha = None
    except Exception as e:
        print(f"Error checking file: {e}")
        sha = None
    
    # Prepare the data for upload
    data = {
        'message': f'Add {rel_path}',
        'content': encoded_content,
        'branch': branch
    }
    
    if sha:
        data['sha'] = sha
    
    try:
        req = Request(url, data=json.dumps(data).encode('utf-8'), method='PUT')
        req.add_header('Authorization', f'token {token}')
        req.add_header('Accept', 'application/vnd.github.v3+json')
        req.add_header('Content-Type', 'application/json')
        
        response = urlopen(req)
        result = json.loads(response.read())
        print(f"✓ Uploaded: {rel_path}")
        return True
    except URLError as e:
        print(f"✗ Failed to upload {rel_path}: {e}")
        return False

def main():
    print("=" * 60)
    print("GitHub Repository Upload Tool")
    print("=" * 60)
    
    owner = "prasanasahoo001"
    repo = "June_Playwright_pythn-2026"
    repo_dir = r"c:\Playwright_Python\Advance session_Playwright_2026\APItesting_2026"
    
    print(f"\nScanning directory: {repo_dir}")
    
    # Get list of files to upload
    files_to_upload = []
    for root, dirs, files in os.walk(repo_dir):
        # Skip .git and __pycache__ directories
        dirs[:] = [d for d in dirs if d not in ['.git', '__pycache__', '.vscode', 'allure-results']]
        
        for file in files:
            if not file.endswith(('.pyc', '.pyo', '.json', '.md')):
                file_path = os.path.join(root, file)
                files_to_upload.append(file_path)
    
    print(f"Found {len(files_to_upload)} files to upload\n")
    
    print("Note: To upload files via GitHub API, you need:")
    print("1. A GitHub Personal Access Token")
    print("2. The repository must already exist on GitHub")
    print("\nPlease ensure these prerequisites are met before proceeding.\n")
    
    for file_path in files_to_upload[:5]:  # Upload first 5 files as demo
        upload_file_to_repo(owner, repo, file_path)

if __name__ == "__main__":
    main()
