# Setup Guide (Ollama)

This project uses a local Ollama model via `agents/ollama_wrapper.py`.

## 1. Create and Activate a Virtual Environment

Windows (PowerShell):
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Windows (Command Prompt):
```cmd
python -m venv venv
venv\Scripts\activate.bat
```

macOS/Linux:
```bash
python -m venv venv
source venv/bin/activate
```

## 2. Install Dependencies

```bash
pip install -r requirements.txt
```

## 3. Install and Run Ollama

- Install Ollama from https://ollama.ai
- Start the server:
```bash
ollama serve
```
- Pull the default model:
```bash
ollama pull mistral
```

For more details, see OLLAMA_SETUP.md.

## 4. Optional Environment Variables

```powershell
$env:OLLAMA_MODEL = "mistral"
$env:OLLAMA_BASE_URL = "http://localhost:11434"
```

## 5. Verify Ollama Integration

```bash
python test_ollama.py
```

## 6. Run the System

```bash
python run.py "Build a Python calculator with add, subtract, multiply functions"
```
