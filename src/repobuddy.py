import subprocess
from pathlib import Path

import typer
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.markdown import Markdown
from rich.status import Status

console = Console()
app = typer.Typer(help="RepoBuddy: Explain repositories using GitHub Copilot CLI")


# ✅ This callback forces Typer into multi-command mode (so subcommands like `explain` work)
@app.callback()

def main():
    """RepoBuddy CLI (Windows-friendly)."""
    pass


def print_header(title: str, subtitle: str | None = None):
    text = f"[bold cyan]{title}[/bold cyan]"
    if subtitle:
        text += f"\n[dim]{subtitle}[/dim]"
    console.print(Panel.fit(text, border_style="cyan"))


def print_context_table(command_name: str, target_path: Path):
    table = Table(title="Run Context", show_header=True, header_style="bold magenta")
    table.add_column("Item", style="bold")
    table.add_column("Value")

    table.add_row("Command", command_name)
    table.add_row("Target Path", str(target_path))
    table.add_row("OS", "Windows 10")
    table.add_row("Copilot CLI", "copilot (authenticated)")

    console.print(table)


def collect_repo_context(repo_root: Path) -> str:
    """Collect basic repo context: top-level structure + README snippet."""
    lines = ["Repository structure (top-level):"]

    try:
        for item in repo_root.iterdir():
            if item.name.startswith("."):
                continue
            suffix = "/" if item.is_dir() else ""
            lines.append(f"- {item.name}{suffix}")
    except Exception as e:
        lines.append(f"- (Could not list directory: {e})")

    for name in ["README.md", "README.txt", "README"]:
        readme = repo_root / name
        if readme.exists() and readme.is_file():
            lines.append("\nREADME content (snippet):")
            lines.append(readme.read_text(encoding="utf-8", errors="ignore")[:3000])
            break

    return "\n".join(lines)


def _clean_copilot_output(text: str) -> str:
    """
    Optional cleanup to make demo output nicer.
    Keeps the useful content while removing some verbose Copilot stats if present.
    """
    lines = text.splitlines()
    filtered = []
    for line in lines:
        # Hide some session telemetry lines if they appear
        if line.strip().startswith("Total usage est:"):
            continue
        if line.strip().startswith("API time spent:"):
            continue
        if line.strip().startswith("Total session time:"):
            continue
        if line.strip().startswith("Total code changes:"):
            continue
        if line.strip().startswith("Breakdown by AI model:"):
            continue
        if "claude-haiku" in line:
            continue
        filtered.append(line)
    return "\n".join(filtered).strip()


def ask_copilot(prompt: str) -> str:
    """Ask GitHub Copilot CLI and return whatever it prints."""
    try:
        result = subprocess.run(
            ["copilot"],
            input=prompt.encode("utf-8"),
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            check=False,
        )
        out = result.stdout.decode("utf-8", errors="ignore").strip()
        return _clean_copilot_output(out)
    except FileNotFoundError:
        return (
            "Copilot CLI not found.\n\n"
            "Install:\n"
            "  winget install GitHub.Copilot\n\n"
            "Login:\n"
            "  copilot\n"
            "  /login"
        )


@app.command("explain")
def explain(
    path: str = typer.Argument(".", help="Path to a repo folder or a file inside it (default: current folder).")
):
    """Explain a repository (or a file) in beginner-friendly terms."""
    target = Path(path).resolve()
    if not target.exists():
        console.print("[bold red]Error:[/bold red] The specified path does not exist.")
        raise typer.Exit(code=2)

    if target.is_file():
        repo_root = target.parent
        focus = f"Explain what this file does: {target.name}"
    else:
        repo_root = target
        focus = "Explain this repository."

    print_header("RepoBuddy — Repository Explanation", "Beginner-friendly repo understanding (Windows-first)")
    print_context_table("explain", target)

    context = collect_repo_context(repo_root)

    prompt = f"""
You are a senior developer assistant.
Target OS: Windows 10.
Audience: beginner.

Task:
{focus}

Output format:
1) 2-3 sentence summary
2) Key components (bullets)
3) What to read first (top 5 files/folders)
4) How to run THIS tool (RepoBuddy) correctly on Windows PowerShell
5) Any Windows gotchas

Repo context:
{context}

IMPORTANT:
- DO NOT create or write any files. Output text only.
- Do not mention Copilot internal folders like .copilot/session-state.
RepoBuddy is run like:
python src\\repobuddy.py explain <path>
Do NOT output commands that assume a different CLI structure.
""".strip()

    with Status("[bold yellow]🤖 Asking GitHub Copilot CLI...[/bold yellow]", console=console, spinner="dots"):
        response = ask_copilot(prompt)

    console.print(Markdown(response))


@app.command("how-to-run")
def how_to_run(
    path: str = typer.Argument(".", help="Path to a repo folder (default: current folder).")
):
    """Generate Windows PowerShell steps to install and run the target repository."""
    target = Path(path).resolve()
    if not target.exists():
        console.print("[bold red]Error:[/bold red] The specified path does not exist.")
        raise typer.Exit(code=2)

    repo_root = target if target.is_dir() else target.parent

    print_header("RepoBuddy — How to Run", "Windows PowerShell setup & run instructions")
    print_context_table("how-to-run", target)

    context = collect_repo_context(repo_root)

    prompt = f"""
You are a senior developer assistant.
Target OS: Windows 10.
Audience: beginner.

Task:
Write step-by-step Windows PowerShell commands to install dependencies and run THIS repository.

Output format:
1) Quick summary (1-2 lines)
2) Prerequisites (bullets)
3) Setup steps (numbered, with PowerShell commands)
4) How to run (PowerShell commands)
5) How to run tests (if applicable)
6) Troubleshooting (top 5 issues)

Repo context:
{context}

IMPORTANT:
- DO NOT create or write any files (no SETUP.md, no README edits). Output text only.
- Do not mention Copilot internal folders like .copilot/session-state.
- If the repo looks like Python, suggest venv + pip steps (prefer: pip install -r requirements.txt if present).
- If Node.js, suggest npm install + npm run steps.
- If no clear run instructions exist, say what is missing and suggest a reasonable default.
""".strip()

    with Status("[bold yellow]⚙️ Generating Windows instructions via Copilot CLI...[/bold yellow]", console=console, spinner="dots"):
        response = ask_copilot(prompt)

    console.print(Markdown(response))


if __name__ == "__main__":
    app()
