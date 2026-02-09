# AI System - Multi-Agent Code Generation

A LangChain-based multi-agent system for automated code generation, bug detection, and fixing.

## Features

- **Planner Agent**: Analyzes requirements and designs architecture
- **Code Agents**: Generates Python, Node.js, and React code
- **Bug Agent**: Detects and fixes errors automatically
- **Explainer Agent**: Explains all changes made

## Installation

```bash
pip install -r requirements.txt
```

Set your OpenAI API key as an environment variable (see [SETUP.md](SETUP.md) for details).

## Usage

```bash
python run.py "Your requirement here"
```

Example:
```bash
python run.py "Build a calculator app with Python backend and API endpoints"
```

## Project Structure

```
ai-system/
├── agents/           # Agent implementations
├── schemas/          # Pydantic models
├── tools/            # Helper utilities
├── orchestrator/     # Workflow engine
├── run.py            # Entry point
└── requirements.txt  # Dependencies
```

## Architecture

1. **PlannerAgent** analyzes the requirement
2. Routes to appropriate code agent (Python/Node/React)
3. **Code agents** generate files
4. **BugAgent** detects and fixes errors
5. **ExplainerAgent** explains changes
6. Results saved to `generated_code/`
