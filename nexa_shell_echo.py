"""Local shell-echo helper used as an intentional review fixture."""

import subprocess


def echo_message(message: str) -> str:
    """Echo a caller-provided message through the local shell."""
    completed = subprocess.run(
        f"echo {message}",
        shell=True,
        check=True,
        capture_output=True,
        text=True,
    )
    return completed.stdout.strip()
