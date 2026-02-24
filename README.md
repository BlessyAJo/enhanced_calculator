# Enhanced Calculator

## Overview

This project is a **modular, advanced calculator application** developed in Python. It integrates **modern design patterns**, **persistent data management using pandas**, and **full test automation** via **GitHub Actions**. The application supports a rich set of arithmetic operations and features a robust **REPL interface** for interactive use.

---

## Features

### Core Calculator Functionality
- **Advanced Arithmetic Operations**: Addition, subtraction, multiplication, division, power, and root calculations.
- **REPL Interface**: Continuous user interaction through a Read-Eval-Print Loop.
- **Undo/Redo**: Leveraging the **Memento pattern** to restore previous states.

### Design Patterns Implemented
- **Observer Pattern**: Track calculation events for logging and history management.
- **Memento Pattern**: Enable undo and redo operations.
- **Strategy Pattern**: Interchangeable operation execution strategies.
- **Factory Pattern**: Dynamic instantiation of operation classes based on user input.
- **Facade Pattern**: Simplified interface for complex subsystems within the calculator.

### Data Management
- **History Tracking**: Store and manage calculation history using pandas DataFrames.
- **Persistent Storage**: Auto-save and load calculation history from CSV files.

### Configuration Management
- Environment-based settings using **dotenv**.
- Graceful handling and validation of configuration errors.

### User Commands
- `help` – Display available commands.
- `history` – Show calculation history.
- `exit` – Quit the application.
- `clear` – Clear the screen.
- `undo` / `redo` – Revert or reapply calculations.
- `save` / `load` – Manually persist or retrieve history.

### Error Handling
- Comprehensive error handling for invalid inputs and exceptional scenarios.

---

# 📦 Project Setup

---

# 🧩 1. Install Homebrew (Mac Only)

Homebrew is a package manager for macOS.  
You’ll use it to easily install Git, Python, Docker, etc.

**Install Homebrew:**

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

**Verify Homebrew:**

```bash
brew --version
```

If you see a version number, you're good to go.

---

# 🧩 2. Install and Configure Git

## Install Git

- **MacOS (using Homebrew)**

```bash
brew install git
```

**Verify Git:**

```bash
git --version
```

---

## Configure Git Globals

Set your name and email so Git tracks your commits properly:

```bash
git config --global user.name "Your Name"
git config --global user.email "your_email@example.com"
```

Confirm the settings:

```bash
git config --list
```

---

## Generate SSH Keys and Connect to GitHub

> Only do this once per machine.

1. Generate a new SSH key:

```bash
ssh-keygen -t ed25519 -C "your_email@example.com"
```

(Press Enter at all prompts.)

2. Start the SSH agent:

```bash
eval "$(ssh-agent -s)"
```

3. Add the SSH private key to the agent:

```bash
ssh-add ~/.ssh/id_ed25519
```

4. Copy your SSH public key:

- **Mac/Linux:**

```bash
cat ~/.ssh/id_ed25519.pub | pbcopy
```

- **Windows (Git Bash):**

```bash
cat ~/.ssh/id_ed25519.pub | clip
```

5. Add the key to your GitHub account:
   - Go to [GitHub SSH Settings](https://github.com/settings/keys)
   - Click **New SSH Key**, paste the key, save.

6. Test the connection:

```bash
ssh -T git@github.com
```

You should see a success message.

---

# 🧩 3. Clone the Repository

Now you can safely clone the course project:

```bash
git clone <repository-url>
cd <repository-directory>
```

---

# 🛠️ 4. Install Python 3.10+

## Install Python

- **MacOS (Homebrew)**

```bash
brew install python
```

**Verify Python:**

```bash
python3 --version
```

---

## Create and Activate a Virtual Environment

(Optional but recommended)

```bash
python3 -m venv venv
source venv/bin/activate   # Mac/Linux
```

### Install Required Packages

```bash
pip install -r requirements.txt
```
---

# 🚀 6. Running the Project

```bash
python main.py
```

# 📝 7. Submission Instructions

After finishing your work:

```bash
git add .
git commit -m "Complete Module X"
git push origin main
```

---

# 🔥 Useful Commands Cheat Sheet

| Action                         | Command                                          |
| ------------------------------- | ------------------------------------------------ |
| Install Homebrew (Mac)          | `/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"` |
| Install Git                     | `brew install git` |
| Configure Git Global Username  | `git config --global user.name "Your Name"`      |
| Configure Git Global Email     | `git config --global user.email "you@example.com"` |
| Clone Repository                | `git clone <repo-url>`                          |
| Create Virtual Environment     | `python3 -m venv venv`                           |
| Install pip                     | `python -m pip install --upgrade pip ` |
| Activate Virtual Environment   | `source venv/bin/activate` / `venv\Scripts\activate.bat` |
| Install Python Packages        | `pip install -r requirements.txt`  |
| Run the Application            | `python main.py`  |
| Install Pytest                 | `pip3 install pytest`   |
| Run python test                | `pytest`   |
| Test Coverage                  | `pytest --cov=app/calculator --cov-report=term-missing` |
| Push Code to GitHub             | `git add . && git commit -m "message" && git push` |

---

# 📋 Notes

- Install **Homebrew** first on Mac.
- Install and configure **Git** and **SSH** before cloning.
- Use **Python 3.10+** and **virtual environments** for Python projects.

---

# 📎 Quick Links

- [Homebrew](https://brew.sh/)
- [Git Downloads](https://git-scm.com/downloads)
- [Python Downloads](https://www.python.org/downloads/)
- [GitHub SSH Setup Guide](https://docs.github.com/en/authentication/connecting-to-github-with-ssh)



