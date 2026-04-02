# Agentic AI Backlog Planner - Windows Setup

## 1. Install Python
Install Python 3.10 or newer from the official Python website.
During installation, enable **Add Python to PATH**.

## 2. Open PowerShell in the project folder
Place all project files in one folder, for example:

`C:\Users\YourName\Desktop\agent_mvp`

Then open PowerShell in that folder.

## 3. Create a virtual environment
```powershell
python -m venv .venv
```

## 4. Activate the virtual environment
```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks the script, run this once in the same PowerShell window:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```
Then activate again.

## 5. Install dependencies
```powershell
pip install -r requirements.txt
```

## 6. Create your .env file
Copy `.env.example` to `.env` and put your real OpenAI API key inside.

PowerShell command:
```powershell
Copy-Item .env.example .env
```

Then edit `.env` so it looks like this:
```text
OPENAI_API_KEY=your_real_openai_api_key_here
```

## 7. Run the Streamlit app
```powershell
streamlit run app.py
```

A browser tab should open automatically.

## 8. Run the agent without the UI
If you want to test only the backend:
```powershell
python agent.py
```

## 9. Expected files
You should have these files in the folder:
- `app.py`
- `agent.py`
- `prompts.py`
- `backlog_sample.csv`
- `requirements.txt`
- `.env`

## 10. What the app does
The app loads a backlog CSV, sends it to the OpenAI model, and returns:
- task priorities
- suggested owner roles
- suggested deadline days
- blockers and risks
- sprint goal and sprint summary

It also saves outputs into the `results` folder.

## 11. Common errors
If you get `OPENAI_API_KEY is not set`, your `.env` file is missing or incorrect.

If you get `python is not recognized`, Python was not added to PATH.

If you get a package install error, first upgrade pip:
```powershell
python -m pip install --upgrade pip
```

Then install requirements again.
