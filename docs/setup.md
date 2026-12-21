python --version

python -m pip --version

git status

git log -2 --oneline

python -m pytest --version

////////

Excellent. Your environment is healthy. We can proceed without reinstalling Python or Git.

Let's review the results.

## **1. Environment verification**

All five checks passed

| Component           | Your environment              | Assessment |
| ------------------- | ----------------------------- | ---------- |
| Python              | 3.13.1                        | Good       |
| pip                 | 25.3                          | Good       |
| Git                 | Available                     | Good       |
| Git branch          | master                        | Good       |
| Git synchronization | Up to date with origin/master | Good       |
| pytest              | 9.1.1                         | Available  |

Your latest Git commits are also confirmed:

```
6d158c2 chore: organize initial project documentation
ea76827 chore: initialize AREDVI Phase 2 repository
```

## **2. One important thing to understand**

Currently, your Python and pytest are installed in the global Python environment.

For example:

```
Python313\Lib\site-packages\pytest
```

This is not yet an isolated project environment.

**Why does this matter?**

Imagine AREDVI requires one version of a Python library, while another project requires a different version.

Without isolation, dependencies can conflict.

A virtual environment gives each project its own dependency installation.

**Global Python**

Shared interpreter installation

Python 3.13.1

Global pip packages

**AREDVI virtual environment**

`.venv/`

- Project interpreter access
- Project-specific pip packages
- Project-specific pytest

The virtual environment uses the existing Python installation as its base. It does not install another Python version.

## **3. Day 1 — Task 2: Create virtual environment**

From your current project directory, execute:

**Step 1 — Create the environment**

```
python -m venv .venv
```

**Step 2 — Activate it**

Since you are using Windows CMD:

```
.venv\Scripts\activate
```

Your terminal should now look similar to:

```
(.venv) C:\Users\...\aredvi-investment>
```

**Step 3 — Verify the interpreter**

```
python --version

where python

python -m pip --version
```

Notice that the first Python path should now point to:

```
aredvi-investment\.venv\Scripts\python.exe
```

**Step 4 — Check pytest**

```
python -m pytest --version
```

It may report that pytest is not installed. That is expected because we have isolated the environment.

Do not install anything yet. We will establish project dependency management properly in the next step.

## **4. What I want you to understand**

Before proceeding, remember this distinction:

- `python -m venv .venv` creates an isolated environment.
- `activate` tells your terminal to use that environment.
- `python -m pip` installs packages through the currently selected interpreter.
- `deactivate` exits the virtual environment.

This is foundational Python production engineering.

**Your next assignment:** Create and activate `.venv`, then share the output of the four verification commands.

We will then establish the dependency management strategy and pytest setup using the isolated environment.

///////////

Perfect! Your virtual environment has been created and activated successfully.

More importantly, your output demonstrates that you understand the difference between the global Python installation and the project-specific environment.

Let's review before proceeding.

## **1. Verification results**

Virtual environment working correctly

| Check               | Result                       |
| ------------------- | ---------------------------- |
| Python version      | 3.13.1                       |
| Virtual environment | Created                      |
| Activation          | Successful                   |
| Active Python path  | `.venv\Scripts\python.exe`   |
| pip                 | 24.3.1 inside `.venv`        |
| pytest              | Not installed inside `.venv` |

### **Understanding your&#x20;**`where python`**&#x20;output**

You received four paths:

```
.venv\Scripts\python.exe
Python313\python.exe
WindowsApps\python.exe
anaconda3\python.exe
```

Why are there four?

Windows searches for executables using the PATH environment variable.

When you activate `.venv`, its Scripts directory is placed first in PATH.

Therefore, when you execute:

```
python
```

Windows selects:

```
.venv\Scripts\python.exe
```

The other Python installations remain available, but they are not selected by this command.

**This is exactly what we wanted.**

### **Why pytest is missing**

Previously, pytest was installed globally.

Creating `.venv` did not copy all global packages into it.

That isolation is intentional.

We will now install pytest into the project environment.

# **2. Next task: Establish dependency management**

Before installing packages, let's understand the engineering problem.

Suppose another developer clones AREDVI from GitHub.

How will that developer know which Python packages to install?

We need a dependency manifest.

For our initial setup, let's use `requirements-dev.txt`.

It will record development dependencies such as pytest.

Later, we can establish the complete application packaging configuration as the backend grows.

## **Step 1 — Create requirements-dev.txt**

Inside your repository root, create:

requirements-dev.txt

```
pytest==9.1.1
```

Why pin the version?

Because we want reproducible development environments rather than allowing different developers to unknowingly install different pytest versions.

## **Step 2 — Install dependencies**

Your terminal should still show `(.venv)`.

Execute:

```
python -m pip install -r requirements-dev.txt
```

This tells pip to read the dependency manifest and install its packages into the active virtual environment.

## **Step 3 — Verify**

```
python -m pytest --version
```

Expected:

```
pytest 9.1.1
```

## **Step 4 — Check Git ignore configuration**

We must ensure that the virtual environment never gets pushed to GitHub.

Open `.gitignore` and verify it contains:

```
.venv/
__pycache__/
*.py[cod]
.pytest_cache/
```

If any are missing, add them.

Why?

- `.venv/`: contains locally installed dependencies and interpreter files.
- `__pycache__/`: contains generated Python bytecode.
- `.pytest_cache/`: contains temporary testing information.

We commit dependency manifests, not the virtual environment itself.

# **3. What we are learning**

We have established three important engineering concepts:

| Concept             | Responsibility                           |
| ------------------- | ---------------------------------------- |
| Python interpreter  | Executes Python code                     |
| Virtual environment | Isolates project dependencies            |
| Dependency manifest | Records packages required by the project |

The relationship is:

**requirements-dev.txt**

Declares development dependencies

**pip install -r**

Installs declared packages

**.venv**

Isolated project environment

## **Your next assignment**

Complete these three things:

1. Create `requirements-dev.txt`.
2. Install pytest.
3. Verify `.gitignore`.

Then share:

```
python -m pytest --version

git status
```

**One important point:** We will not write our first application code until we have a proper project structure and a working test infrastructure.

After this, we will move into Python packages, modules and import boundaries — understanding how to organize a backend that can grow without becoming difficult to maintain.

////////
I see the issue. Don't worry — this is a simple file-location mistake, not a Python or pip problem.

## **1. Why did the command fail?**

Look carefully at your VS Code Explorer.

Your file is currently located here:

```
aredvi-investment/
    docs/
        requirements-dev.txt
```

But your terminal is executing commands from:

```
aredvi-investment/
```

When you execute:

```
python -m pip install -r requirements-dev.txt
```

pip searches for:

```
aredvi-investment/requirements-dev.txt
```

It does not automatically search inside `docs/`.

Therefore, you received:

```
ERROR: Could not open requirements file:
No such file or directory
```

## **2. Correct the location**

I recommend keeping dependency manifests in the repository root, not inside `docs/`.

Your structure should become:

**aredvi-investment/**

&#x20;README.md

&#x20;ROADMAP.md

&#x20;requirements-dev.txt&#x20;

Move here



&#x20;.gitignore

&#x20;.venv/

&#x20;docs/

&#x20;decisions/

In VS Code:

1. Right-click `requirements-dev.txt` inside `docs`.
2. Select Cut.
3. Right-click the main `aredvi-investment` folder.
4. Select Paste.

## **3. Run the installation again**

Your virtual environment is already activated. Keep it activated.

Execute:

```
python -m pip install -r requirements-dev.txt
```

Then verify:

```
python -m pytest --version
```

Expected:

```
pytest 9.1.1
```

## **4. Engineering lesson**

There are two independent things involved here:

- **Current working directory:** Where your terminal executes relative file paths.
- **File location:** Where the actual file exists in your repository.

pip uses both to resolve the requirements file.

This is a useful Linux/Windows command-line concept that will also matter when we work with Docker, deployment scripts and CI/CD.

**For now, just move the file and rerun the commands.** Share the output and we will continue.