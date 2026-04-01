# FastAPI Project Setup Steps

## Step 1: Create the Project Folder
```bash
mkdir fastapi
cd fastapi
```

## Step 2: Create Python Virtual Environment
```bash
python -m venv venv
```
- Creates a `venv/` directory inside `fastapi/`
- Uses Python 3.13.2

## Step 3: Activate the Virtual Environment

**On Windows (Git Bash / bash shell):**
```bash
source venv/Scripts/activate
```

**On Windows (Command Prompt):**
```cmd
venv\Scripts\activate.bat
```

**On Windows (PowerShell):**
```powershell
venv\Scripts\Activate.ps1
```

**On Linux/macOS:**
```bash
source venv/bin/activate
```

## Step 4: Verify Activation
```bash
python --version
# Output: Python 3.13.2
```

## Step 5: Install FastAPI and Uvicorn
```bash
pip install fastapi uvicorn
```

**Installed versions:**
- `fastapi` 0.135.1
- `uvicorn` 0.41.0
- `pydantic` 2.12.5 (auto-installed dependency)
- `starlette` 0.52.1 (auto-installed dependency)

## Step 6: Save Dependencies to requirements.txt
```bash
pip freeze > requirements.txt
```

**Generated `requirements.txt` contents:**
```
annotated-doc==0.0.4
annotated-types==0.7.0
anyio==4.12.1
click==8.3.1
colorama==0.4.6
fastapi==0.135.1
h11==0.16.0
idna==3.11
pydantic==2.12.5
pydantic_core==2.41.5
starlette==0.52.1
typing-inspection==0.4.2
typing_extensions==4.15.0
uvicorn==0.41.0
```

## Next Steps (coming soon)
- Create your first FastAPI app (`main.py`)
- Run the server: `uvicorn main:app --reload`
