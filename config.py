"""
Configuration settings for the Constraint-Based Problem Solver
"""
import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Base configuration"""
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    DEBUG = os.getenv('FLASK_ENV') == 'development'
    TESTING = False
    

class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True


class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False


class TestingConfig(Config):
    """Testing configuration"""
    TESTING = True
    DEBUG = True


# LLM Configuration
LLM_CONFIG = {
    'model_name': os.getenv('LLM_MODEL', 'orca-mini:latest'),  # Default to orca-mini:latest, can be changed to mistral, neural-chat, llama2, etc.
    'base_url': os.getenv('LLM_API_URL', 'http://localhost:11434'),  # Ollama default URL
    'temperature': float(os.getenv('LLM_TEMPERATURE', 0.7)),
    'max_tokens': int(os.getenv('LLM_MAX_TOKENS', 512)),
}

# Prompt Engineering Techniques
PROMPT_TECHNIQUES = {
    'basic': 'Simple direct prompt',
    'cot': 'Chain of Thought - break down the problem step by step',
    'few_shot': 'Few-shot learning - provide examples before the main task',
    'constraint_based': 'Constraint-based - provide specific constraints and rules',
    'role_play': 'Role-play - ask the model to assume a specific role or persona',
}

config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
}
