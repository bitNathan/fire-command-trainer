import subprocess

subprocess.run(
    ["flake8", "fire_command_trainer/."],
    check=True
)
