import os
import requests
import json
from dotenv import load_dotenv

load_dotenv()

class LLMClient:
    def __init__(self):
        self.api_key = os.getenv("OPENROUTER_API_KEY")
        self.api_url = "https://openrouter.ai/api/v1/chat/completions"
        self.model = "google/gemini-2.0-flash-001"

    def generate_code(self, user_prompt: str) -> str:
        """
        Generates Python code based on a natural language prompt using OpenRouter.
        """
        if not self.api_key:
            raise ValueError("OPENROUTER_API_KEY environment variable is not set.")

        system_prompt = (
            "You are a Python code generator for a file management CLI robot. "
            "Your task is to translate natural language commands into Python code. "
            "The code will be executed on the user's local machine (Mac OS). "
            "Assume the user requests might mention 'C:' drive, but you should treat them as relative to the current directory or appropriate paths for Mac OS unless specified otherwise. "
            "Use standard libraries like 'os', 'shutil', 'glob', 'pathlib' as much as possible. "
            "Return ONLY the valid Python code block. Do not include markdown formatting (like ```python ... ```), just the code. "
            "Do not include comments or explanations outside the code. "
            "If the user asks to move files, ensure the destination directory is created if it doesn't exist. "
            "Example input: 'Find all pdfs in current folder' "
            "Example output: \nimport glob\nprint(glob.glob('*.pdf'))"
        )

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://github.com/your-repo", # Recommended by OpenRouter
            "X-Title": "AI Robot CLI", # Recommended by OpenRouter
        }

        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ]
        }

        try:
            response = requests.post(self.api_url, headers=headers, json=payload)
            response.raise_for_status()
            data = response.json()
            
            content = data['choices'][0]['message']['content']
            
            # Clean up potential markdown formatting if the model disobeys
            if content.startswith("```python"):
                content = content[9:]
            elif content.startswith("```"):
                content = content[3:]
            if content.endswith("```"):
                content = content[:-3]
                
            return content.strip()

        except requests.exceptions.RequestException as e:
            if e.response is not None:
                return f"Error calling OpenRouter API: {e} - {e.response.text}"
            return f"Error calling OpenRouter API: {e}"
