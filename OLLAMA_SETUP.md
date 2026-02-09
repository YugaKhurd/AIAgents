# Ollama Setup Guide for AI System

## Prerequisites
- Ollama installed on your system
- Download from: https://ollama.ai

## Step 1: Start Ollama Server
```bash
ollama serve
```
This starts the Ollama API server on `http://localhost:11434` (default)

## Step 2: Pull a Model
Before running the AI system, pull at least one model:

### Recommended Models:
- **mistral** (7B) - Default, good balance of speed and quality
  ```bash
  ollama pull mistral
  ```

- **neural-chat** (7B) - Good for conversations
  ```bash
  ollama pull neural-chat
  ```

- **llama2** (7B or 13B) - General purpose, very capable
  ```bash
  ollama pull llama2
  ```

- **dolphin-mixtral** (8x7B) - Most capable, requires more memory
  ```bash
  ollama pull dolphin-mixtral
  ```

- **openchat** (3.5B) - Lightweight, fast
  ```bash
  ollama pull openchat
  ```

## Step 3: Configure Environment
Edit `.env` file and set:
```
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=mistral
```

Replace `mistral` with your preferred model.

## Step 4: Install Dependencies
```bash
pip install -r requirements.txt
```

## Step 5: Run the AI System
```bash
python run.py "Build a todo app with Python backend"
```

## Troubleshooting

### "Error: 404 - Model not found"
- Make sure Ollama server is running: `ollama serve`
- Pull the model: `ollama pull mistral`

### "Connection refused"
- Ensure Ollama is running and listening on `http://localhost:11434`
- Check firewall settings if accessing from remote machine

### Slow responses
- Consider using a smaller model (openchat, neural-chat)
- Increase system RAM
- Use GPU acceleration if available

## Model Recommendations by Use Case

### Code Generation (BugAgent, etc.)
- **dolphin-mixtral** - Most capable at code understanding
- **llama2** - Good balance of speed and quality
- **mistral** - Fast and decent quality

### Text Explanation
- **neural-chat** - Best for conversational responses
- **mistral** - Good general purpose

### Lightweight (Limited Resources)
- **openchat** - 3.5B, very fast
- **neural-chat** - 7B, lightweight
- **mistral** - 7B, balanced

## Advanced Configuration

### Custom Base URL
If Ollama is running on a different machine:
```
OLLAMA_BASE_URL=http://192.168.1.100:11434
```

### Adjust Generation Parameters
Modify `agents/ollama_wrapper.py` to adjust:
- `temperature` - Higher = more creative (0-1)
- `top_p` - Nucleus sampling
- `num_predict` - Max tokens to generate
- `repeat_penalty` - Penalize repetition

## Performance Tips

1. **Use smaller models for development** - openchat or neural-chat
2. **Use GPU if available** - Follow Ollama GPU setup
3. **Monitor memory usage** - Mistral uses ~4GB, Dolphin uses ~25GB
4. **Increase context window** - For longer code analysis

## See Also
- [Ollama Documentation](https://github.com/ollama/ollama)
- [Model Library](https://ollama.ai/library)
