from agents.ollama_wrapper import OllamaChatWrapper


class BaseAgent:
    def __init__(self, model: str = None):
        self.llm = OllamaChatWrapper(model=model)

    def run(self, **kwargs):
        raise NotImplementedError
