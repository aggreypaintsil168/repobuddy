# Copilot Instructions for RepoBuddy

## Project Overview

**RepoBuddy** is a Python CLI tool designed to help users understand GitHub repositories. It provides:
- Plain-English explanations of what a repository does
- Beginner-friendly descriptions of folders and files
- Windows PowerShell instructions for running projects

**Primary Audience:** Windows 10 users with beginner to intermediate development experience

## Development Setup

This is a Python project with minimal dependencies currently. No formal build or test infrastructure is set up yet.

### Running the Project

```powershell
python src\repobuddy.py
```

## Architecture

**Current Structure:**
- `src\repobuddy.py` - Main entry point for the CLI tool

**Design Pattern:**
The tool is designed to accept a GitHub repository path/URL and output structured explanations. As it grows, it will likely need:
- Repository analysis logic (parsing directories, reading files)
- Explanation generation (LLM or template-based)
- Output formatting (for Windows terminal)

## Key Conventions

1. **Windows-First Development** - All code and documentation assumes Windows 10+ environment
   - Use Windows paths (backslashes `\` not forward slashes)
   - Target PowerShell as the primary shell
   - Test on Windows before committing

2. **Beginner-Friendly Code** - Code should be understandable to developers new to the project
   - Avoid overly abstract patterns
   - Use clear variable and function names
   - Include docstrings for non-obvious logic

3. **Output Format** - Always produce structured, step-by-step explanations
   - Use numbered lists for instructions
   - Use headers for organization
   - Avoid jargon; explain terms when necessary

4. **Safety First** - Never suggest destructive commands
   - Avoid `rm`, `del` without explicit user confirmation
   - Test operations in isolation before suggesting them
   - Document any permanent changes clearly

## Next Steps for Development

As this project expands, consider adding:
- `requirements.txt` or `pyproject.toml` for dependency management
- A simple test structure once core functionality is implemented
- Error handling for invalid repository inputs
- Configuration for managing different output formats or detail levels

## Notes for Contributors

- Focus on clarity over complexity
- Assume users may not be comfortable with CLI tools or Python yet
- Test explanation output with actual use cases to ensure clarity
- Document any external APIs or services used (e.g., GitHub API)
