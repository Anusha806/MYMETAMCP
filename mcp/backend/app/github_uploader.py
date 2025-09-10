from github import Github
import os

def upload_file_to_github(file_path: str, commit_message: str = "Add generated MCP package"):
    token = os.getenv("GITHUB_TOKEN")
    repo_name = os.getenv("GITHUB_REPO")

    if not token or not repo_name:
        raise Exception("Missing GitHub configuration (GITHUB_TOKEN or GITHUB_REPO)")

    g = Github(token)
    repo = g.get_repo(repo_name)

    with open(file_path, "rb") as f:
        content = f.read()

    file_name = os.path.basename(file_path)

    try:
        existing_file = repo.get_contents(file_name)
        repo.update_file(
            path=existing_file.path,
            message=commit_message,
            content=content,
            sha=existing_file.sha
        )
    except Exception:
        repo.create_file(file_name, commit_message, content)
