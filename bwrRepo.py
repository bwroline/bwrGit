
import subprocess

def run_git_command(command):
    try:
        # Executes command and waits for it to complete
        result = subprocess.run(command, capture_output=True, text=True, check=True)
        print(f"Success: {result.stdout}")
    except subprocess.CalledProcessError as e:
        print(f"Error: {e.stderr}")

# Examples of automatic commands:
run_git_command(["git", "add", "."])
run_git_command(["git", "commit", "-m", "Automatic commit from Android"])
run_git_command(["git", "push", "origin", "main"])

'''from git import Repo

bwr_repo = Repo('/storage/emulated/0/PROS/Bwroline')
bwr_repo.git.add(A=True)
bwr_repo.index.commit('Auto updates')
origin = bwr_repo.remote(name='origin')
origin.push()'''
# git.refresh("/storage/emulated/0/PROS/Bwroline/.git")
