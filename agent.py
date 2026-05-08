from pathlib import Path
import subprocess


ALLOWED_SUFFIXES = {".py", ".md", ".txt", ".toml", ".yaml", ".yml", ".json"}


def list_files(repo_path: Path) -> list[Path]:
    return [
        path
        for path in repo_path.rglob("*")
        if path.is_file() and path.suffix in ALLOWED_SUFFIXES and ".git" not in path.parts
    ]


def read_file(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def run_tests(repo_path: Path) -> str:
    result = subprocess.run(
        ["python", "-m", "pytest"],
        cwd=repo_path,
        capture_output=True,
        text=True,
        check=False,
    )
    return result.stdout + "\n" + result.stderr


def get_diff(repo_path: Path) -> str:
    result = subprocess.run(
        ["git", "diff"],
        cwd=repo_path,
        capture_output=True,
        text=True,
        check=False,
    )
    return result.stdout


def main() -> None:
    repo_path = Path(input("Repo path: ")).expanduser().resolve()
    task = input("Task: ")

    print("\nTask")
    print(task)

    print("\nFiles")
    for file_path in list_files(repo_path):
        print(file_path.relative_to(repo_path))

    print("\nNext step")
    print("Connect an LLM planner here to choose files, write a patch, run tests, and summarize the diff.")


if __name__ == "__main__":
    main()

