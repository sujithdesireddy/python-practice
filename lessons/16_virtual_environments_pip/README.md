# Lesson 16 — pip and Virtual Environments

Virtual environments keep each project's installed packages separate.

## Windows PowerShell
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If activation is blocked, run the environment's Python directly:
```powershell
.\.venv\Scripts\python.exe --version
```

## macOS/Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
```

## pip basics
```bash
python -m pip --version
python -m pip install requests
python -m pip freeze > requirements.txt
python -m pip install -r requirements.txt
```

Use `python -m pip` so pip belongs to the Python interpreter you are running. Keep `.venv/` out of Git.

## Practice
1. Create a virtual environment for a small project.
2. Install one package and import it.
3. Export dependencies to requirements.txt.
4. Recreate the environment from that file.
5. Explain why each project should have its own environment.

- [ ] I can create a virtual environment.
- [ ] I can install and list packages.
- [ ] I can use requirements.txt.
