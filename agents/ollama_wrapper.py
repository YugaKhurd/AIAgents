"""
Ollama wrapper for LangChain compatibility.
Provides a ChatOllama-like interface for local Ollama models.
"""

import os
import json
import re
from typing import Optional, Any, Type
import ollama
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv()


class OllamaChatWrapper:
    """
    Wrapper around Ollama to provide a ChatOpenAI-like interface.
    This allows seamless replacement of OpenAI with local Ollama models.
    """

    def __init__(
        self,
        model: str = None,
        base_url: str = None,
        temperature: float = 0,
    ):
        """
        Initialize Ollama chat wrapper.
        
        Args:
            model: The Ollama model name (e.g., 'mistral', 'llama2')
            base_url: The Ollama API base URL (default: http://localhost:11434)
            temperature: Sampling temperature (0-1, default: 0 for deterministic)
        """
        self.model = model or os.getenv("OLLAMA_MODEL", "mistral")
        self.base_url = base_url or os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
        self.temperature = temperature
        self.client = ollama.Client(host=self.base_url)
        self.output_schema = None

    def invoke(self, messages: Any, **kwargs) -> Any:
        """
        Invoke the model with input messages.
        
        Args:
            messages: Either a string (prompt) or list of message dicts
            
        Returns:
            A response object with a 'content' attribute
        """
        # Handle string input (simple prompt)
        if isinstance(messages, str):
            prompt = messages
        # Handle list of message dicts (chat format)
        elif isinstance(messages, list):
            # Convert to prompt format
            prompt = "\n".join(
                f"{msg.get('role', 'user').upper()}: {msg.get('content', '')}"
                for msg in messages
            )
        else:
            prompt = str(messages)

        try:
            response = self.client.generate(
                model=self.model,
                prompt=prompt,
                stream=False,
                options={
                    "temperature": self.temperature,
                },
            )
            
            # Check if we need structured output
            if self.output_schema:
                raw_response = response.get("response", "")
                return self._parse_structured_output(raw_response)
            
            # Return a response object with 'content' attribute
            return OllamaResponse(response.get("response", ""))
        except Exception as e:
            raise RuntimeError(
                f"Ollama error: {str(e)}\n"
                f"Make sure Ollama is running and model '{self.model}' is pulled.\n"
                f"Pull model with: ollama pull {self.model}"
            )

    def with_structured_output(self, schema: Type[BaseModel]):
        """
        Enable structured output for this model.
        
        Args:
            schema: A Pydantic BaseModel class for the output structure
            
        Returns:
            self to allow method chaining
        """
        self.output_schema = schema
        return self

    def _parse_structured_output(self, response_text: str) -> BaseModel:
        """
        Parse a JSON response into the structured output schema.
        
        Args:
            response_text: The raw text response from Ollama
            
        Returns:
            An instance of the output_schema
        """
        if not self.output_schema:
            return OllamaResponse(response_text)
        
        # Try to extract JSON from the response
        json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
        
        if json_match:
            try:
                json_str = json_match.group(0)
                json_data = json.loads(json_str)
                return self.output_schema(**json_data)
            except (json.JSONDecodeError, ValueError) as e:
                # If JSON parsing fails, use a fallback approach
                # Try to extract simpler patterns or create a default instance
                print(f"Warning: Failed to parse JSON response: {e}")
                # Try to create instance with empty/default values
                try:
                    return self._create_default_instance()
                except Exception as e2:
                    raise ValueError(f"Could not parse structured output: {e2}")
        else:
            raise ValueError(f"No JSON found in response: {response_text}")

    def _create_default_instance(self) -> BaseModel:
        """Create a default instance of the output schema with sample data."""
        if not self.output_schema:
            return OllamaResponse("")
        
        # Get schema fields
        fields = self.output_schema.model_fields
        kwargs = {}
        
        for field_name, field_info in fields.items():
            # Try to provide reasonable defaults
            if field_info.annotation == str:
                kwargs[field_name] = ""
            elif field_info.annotation == int:
                kwargs[field_name] = 0
            elif field_info.annotation == float:
                kwargs[field_name] = 0.0
            elif field_info.annotation == bool:
                kwargs[field_name] = False
            elif hasattr(field_info.annotation, '__origin__') and field_info.annotation.__origin__ is list:
                kwargs[field_name] = []
            else:
                kwargs[field_name] = None
        
        return self.output_schema(**kwargs)

    def __call__(self, *args, **kwargs) -> Any:
        """Allow the wrapper to be called directly."""
        return self.invoke(*args, **kwargs)


class OllamaResponse:
    """Response wrapper to provide OpenAI-like interface."""

    def __init__(self, content: str):
        """Initialize response with content."""
        self.content = content

    def __str__(self) -> str:
        """Return content as string."""
        return self.content

    def __repr__(self) -> str:
        """Return representation."""
        return f"OllamaResponse(content='{self.content[:50]}...')"
