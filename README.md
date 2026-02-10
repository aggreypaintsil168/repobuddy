# RepoBuddy (GitHub Copilot CLI Challenge)

RepoBuddy is a **Windows-first Python CLI tool** that uses **GitHub Copilot CLI** to explain GitHub repositories and generate beginner-friendly **Windows PowerShell run instructions**.

Instead of browsing documentation or opening an IDE, you can understand a repository directly from the terminal.

---

## ✨ Features

- **`explain`**  
  Explains what a repository or file does in plain English:
  - Project purpose
  - Key folders and files
  - What to read first

- **`how-to-run`**  
  Generates step-by-step **Windows PowerShell** instructions to install dependencies and run a repository.

---

## 🧠 Why GitHub Copilot CLI?

RepoBuddy invokes **GitHub Copilot CLI directly from the terminal** as an AI backend.

The tool:
1. Collects repository context (folder structure + README)
2. Sends a structured prompt to Copilot CLI
3. Receives a beginner-friendly explanation and run instructions

This demonstrates Copilot CLI beyond IDE autocomplete — as part of a scripted developer workflow.

---

## 🛠 Requirements

- Windows 10
- Python 3.8+
- GitHub Copilot CLI (installed and logged in)

---

## ⚙️ Setup (Windows PowerShell)

```powershell
# Clone the repo
git clone https://github.com/<your-username>/repobuddy.git
cd repobuddy

# Create and activate virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt



---

## 📸 Terminal Screenshots

Below are real terminal screenshots showing **RepoBuddy** in action using **GitHub Copilot CLI**.

### Explain a Repository
![Explain command](screenshots/Screenshots(329).png)
![Explain output](screenshots/Screenshots(330).png)

---

### Generate Windows PowerShell Run Instructions
![How-to-run command](screenshots/Screenshots(332).png)
![How-to-run command](screenshots/Screenshots(333).png)

---

### Copilot CLI Activity (Proof of Usage)
This screenshot shows GitHub Copilot CLI actively reading directories and files during execution.

![Copilot CLI activity](screenshots/Screenshots(334).png)
