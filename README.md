# AI System - Multi-Agent Code Generation (Ollama)

A small multi-agent system that plans architecture and generates code using a local Ollama model.

## Features
- Planner agent produces a JSON architecture spec
- Python code generation with lint/run fix loop
- Explanation of fixes
- Output saved to generated_code/

## Requirements
- Python 3.10+
- Ollama installed and running (see OLLAMA_SETUP.md)

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
python run.py "Your requirement here"
```

Example:
```bash
python run.py "Build a calculator app with a Python backend and API endpoints"
```

## Project Structure

ai-system/
- agents/           Agent implementations
- orchestrator/     Workflow engine
- schemas/          Pydantic models
- tools/            Helper utilities
- generated_code/   Output directory
- run.py            Entry point

## Notes
- NodeAgent and ReactAgent currently generate placeholders.
- The default Ollama model is `mistral`. Override with `OLLAMA_MODEL`.
