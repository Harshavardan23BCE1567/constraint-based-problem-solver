"""
LLM Handler for communicating with locally hosted LLM
Supports integration with Ollama and other local LLM services
"""
import requests
import json
from typing import Optional, Dict, Any
from config import LLM_CONFIG


class LLMHandler:
    """Handler for local LLM API interactions"""
    
    def __init__(self, base_url: str = None, model_name: str = None):
        """
        Initialize the LLM Handler
        
        Args:
            base_url: Base URL for the LLM API (e.g., http://localhost:11434)
            model_name: Name of the model to use
        """
        self.base_url = base_url or LLM_CONFIG['base_url']
        self.model_name = model_name or LLM_CONFIG['model_name']
        self.temperature = LLM_CONFIG['temperature']
        self.max_tokens = LLM_CONFIG['max_tokens']
    
    def check_status(self) -> bool:
        """Check if LLM service is running"""
        try:
            response = requests.get(f"{self.base_url}/api/tags", timeout=5)
            return response.status_code == 200
        except requests.exceptions.RequestException as e:
            print(f"LLM service error: {str(e)}")
            return False
    
    def generate(
        self,
        prompt: str,
        temperature: Optional[float] = None,
        max_tokens: Optional[int] = None,
        model: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Generate response from LLM
        
        Args:
            prompt: The input prompt
            temperature: Sampling temperature (0-1)
            max_tokens: Maximum tokens in response
            model: Model name (if different from default)
            
        Returns:
            Dict containing response and metadata
        """
        try:
            temp = temperature if temperature is not None else self.temperature
            tokens = max_tokens if max_tokens is not None else self.max_tokens
            model_to_use = model or self.model_name
            
            payload = {
                'model': model_to_use,
                'prompt': prompt,
                'temperature': temp,
                'stream': False,
            }
            
            response = requests.post(
                f"{self.base_url}/api/generate",
                json=payload,
                timeout=120  # Long timeout for generation
            )
            
            if response.status_code == 200:
                result = response.json()
                return {
                    'success': True,
                    'response': result.get('response', ''),
                    'model': model_to_use,
                    'metadata': {
                        'done': result.get('done', True),
                        'total_duration': result.get('total_duration', 0),
                        'load_duration': result.get('load_duration', 0),
                        'prompt_eval_count': result.get('prompt_eval_count', 0),
                        'eval_count': result.get('eval_count', 0),
                    }
                }
            else:
                return {
                    'success': False,
                    'error': f"API error: {response.status_code}",
                    'response': ''
                }
                
        except requests.exceptions.Timeout:
            return {
                'success': False,
                'error': 'Request timeout - LLM is taking too long to respond',
                'response': ''
            }
        except requests.exceptions.ConnectionError:
            return {
                'success': False,
                'error': 'Connection error - Unable to reach LLM service',
                'response': ''
            }
        except Exception as e:
            return {
                'success': False,
                'error': f"Unexpected error: {str(e)}",
                'response': ''
            }
    
    def list_available_models(self) -> list:
        """Get list of available models from the LLM service"""
        try:
            response = requests.get(f"{self.base_url}/api/tags", timeout=5)
            if response.status_code == 200:
                data = response.json()
                models = data.get('models', [])
                return [model.get('name', '') for model in models]
            return []
        except Exception as e:
            print(f"Error fetching models: {str(e)}")
            return []
    
    def validate_prompt(self, prompt: str) -> bool:
        """Validate prompt before sending to LLM"""
        if not prompt or not isinstance(prompt, str):
            return False
        if len(prompt.strip()) == 0:
            return False
        if len(prompt) > 10000:  # Limit prompt length
            return False
        return True
