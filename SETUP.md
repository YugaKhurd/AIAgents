# Setup Guide

## Virtual Environment Created ✓

The virtual environment has been successfully created at:
```
d:\ai-system\venv
```

## How to Activate the Virtual Environment

**On Windows (PowerShell):**
```powershell
.\venv\Scripts\Activate.ps1
```

**On Windows (Command Prompt):**
```cmd
venv\Scripts\activate.bat
```

**On macOS/Linux:**
```bash
source venv/bin/activate
```

## Dependencies Installed ✓

All required packages have been installed:
- **langchain** - Framework for orchestrating LLM workflows
- **langchain-openai** - OpenAI integration for LangChain
- **pydantic** - Data validation using Python type hints
- **flake8** - Python linting tool for code quality

## Setting Your OpenAI API Key

You have 3 options:

### Option 1: Environment Variable (Recommended)

**Windows PowerShell:**
```powershell
$env:OPENAI_API_KEY = "your-api-key-here"
```

**Windows Command Prompt:**
```cmd
set OPENAI_API_KEY=your-api-key-here
```

**macOS/Linux (Bash/Zsh):**
```bash
export OPENAI_API_KEY="your-api-key-here"
```

To make it permanent, add it to your shell profile:
- PowerShell: Add to `$PROFILE`
- Bash: Add to `~/.bashrc`
- Zsh: Add to `~/.zshrc`

### Option 2: .env File

Create a `.env` file in the project root:
```
OPENAI_API_KEY=your-api-key-here
```

Then install python-dotenv:
```bash
pip install python-dotenv
```

And load it in your code:
```python
from dotenv import load_dotenv
load_dotenv()
```

### Option 3: Direct in Code (Not Recommended for Production)

```python
import os
os.environ["OPENAI_API_KEY"] = "your-api-key-here"
```

## Get Your OpenAI API Key

1. Visit https://platform.openai.com/api-keys
2. Log in to your OpenAI account (or create one)
3. Click "Create new secret key"
4. Copy the key and save it securely
5. Use it in one of the methods above

## Tech Stack Used

### Core Framework
- **LangChain** - Multi-agent orchestration framework
- **LangChain OpenAI** - GPT integration via ChatOpenAI

### LLM Model
- **GPT-4o-mini** - Efficient, fast model perfect for code generation and analysis
- Temperature: 0 (deterministic output)
- Uses structured output for schema validation

### Data Validation & Models
- **Pydantic v2** - Type-safe data models with validation
  - ArchitectureSpec
  - Service
  - CodeTask
  - BugReport
  - Explanation

### Code Quality Tools
- **flake8** - Python linting
- **subprocess** - Execute Python code and linting
- **pathlib** - File system operations
- **difflib** - Generate diffs for code changes

### Architecture Pattern
- **Multi-Agent System**: 7 specialized agents
  - PlannerAgent (requirement analysis)
  - PythonAgent (code generation)
  - NodeAgent (placeholder)
  - ReactAgent (placeholder)
  - BugAgent (error detection & fixing)
  - ExplainerAgent (change documentation)
  - BaseAgent (common functionality)

### Design Principles
✓ Simple, modular architecture
✓ Single responsibility per agent
✓ No async/complex frameworks
✓ Production-quality Python code
✓ Temperature 0 for determinism
✓ Structured outputs for reliability

## Running the Project

Once the API key is set up:

```bash
# Activate venv (if not already activated)
.\venv\Scripts\Activate.ps1

# Run the system
python run.py "Your requirement here"

# Example
python run.py "Build a Python calculator with add, subtract, multiply functions"
```

## Verify Installation

To verify all dependencies are installed:
```bash
pip list
```

You should see:
- langchain
- langchain-openai
- pydantic
- flake8
- openai
- And all their dependencies
