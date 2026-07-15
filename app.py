"""
Constraint-Based Problem Solver
Flask Application with Local LLM Integration and Prompt Engineering
"""
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import os
from datetime import datetime

from config import Config, LLM_CONFIG, PROMPT_TECHNIQUES
from llm_handler import LLMHandler
from prompt_engineer import PromptEngineer, ResponseProcessor


# Initialize Flask app
app = Flask(__name__)
app.config.from_object(Config)
CORS(app)

# Initialize LLM Handler
llm_handler = LLMHandler()

# Session storage for history (in production, use database)
session_history = []


@app.route('/')
def index():
    """Render the main page"""
    return render_template('index.html', techniques=PROMPT_TECHNIQUES)


@app.route('/api/health', methods=['GET'])
def health_check():
    """Check if LLM service is running"""
    is_running = llm_handler.check_status()
    return jsonify({
        'status': 'healthy' if is_running else 'unavailable',
        'llm_service': is_running,
        'message': 'LLM service is running' if is_running else 'LLM service is not running. Please start Ollama.'
    })


@app.route('/api/models', methods=['GET'])
def get_models():
    """Get list of available models"""
    models = llm_handler.list_available_models()
    return jsonify({
        'models': models,
        'default_model': LLM_CONFIG['model_name']
    })


@app.route('/api/generate', methods=['POST'])
def generate_response():
    """
    Generate response using LLM with selected prompting technique
    """
    try:
        data = request.get_json()
        
        # Validate input
        user_prompt = data.get('prompt', '').strip()
        technique = data.get('technique', 'basic')
        model = data.get('model', LLM_CONFIG['model_name'])
        temperature = float(data.get('temperature', LLM_CONFIG['temperature']))
        
        if not user_prompt:
            return jsonify({
                'success': False,
                'error': 'Please enter a prompt'
            }), 400
        
        if not llm_handler.validate_prompt(user_prompt):
            return jsonify({
                'success': False,
                'error': 'Invalid prompt. Please check the length and content.'
            }), 400
        
        # Check if LLM service is available
        if not llm_handler.check_status():
            return jsonify({
                'success': False,
                'error': 'LLM service is not available. Please start Ollama and ensure it\'s running on ' + LLM_CONFIG['base_url']
            }), 503
        
        # Create prompt based on selected technique
        engineered_prompt = PromptEngineer.create_prompt_by_technique(
            user_prompt,
            technique
        )
        
        # Generate response
        result = llm_handler.generate(
            engineered_prompt,
            temperature=temperature,
            model=model
        )
        
        if not result['success']:
            return jsonify({
                'success': False,
                'error': result.get('error', 'Unknown error occurred')
            }), 500
        
        # Process response
        response_text = result['response'].strip()
        
        # Store in history
        session_history.append({
            'timestamp': datetime.now().isoformat(),
            'user_prompt': user_prompt,
            'technique': technique,
            'model': model,
            'response': response_text,
            'metadata': result.get('metadata', {})
        })
        
        return jsonify({
            'success': True,
            'response': response_text,
            'model': result['model'],
            'technique': technique,
            'technique_description': PromptEngineer.get_technique_description(technique),
            'metadata': result.get('metadata', {}),
            'key_points': ResponseProcessor.extract_key_points(response_text)
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Internal server error: {str(e)}'
        }), 500


@app.route('/api/history', methods=['GET'])
def get_history():
    """Get session history"""
    return jsonify({
        'history': session_history,
        'count': len(session_history)
    })


@app.route('/api/history/clear', methods=['POST'])
def clear_history():
    """Clear session history"""
    global session_history
    session_history = []
    return jsonify({
        'success': True,
        'message': 'History cleared'
    })


@app.route('/api/technique/<technique_name>', methods=['GET'])
def get_technique_info(technique_name):
    """Get information about a specific technique"""
    description = PromptEngineer.get_technique_description(technique_name)
    return jsonify({
        'technique': technique_name,
        'description': description,
        'full_description': PROMPT_TECHNIQUES.get(technique_name, 'Unknown technique')
    })


@app.template_filter('datetime_format')
def datetime_format(value, format='%Y-%m-%d %H:%M:%S'):
    """Format datetime in templates"""
    if not value:
        return ''
    return value.strftime(format)


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'error': 'Not found'}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({'error': 'Internal server error'}), 500


if __name__ == '__main__':
    print(f"""
    ╔════════════════════════════════════════════════════════╗
    ║   Constraint-Based Problem Solver - Local LLM App      ║
    ╚════════════════════════════════════════════════════════╝
    
    📍 Application running at: http://localhost:5000
    🤖 LLM Service URL: {LLM_CONFIG['base_url']}
    🎯 Default Model: {LLM_CONFIG['model_name']}
    
    📌 Important: Make sure to start Ollama before running this app:
       ollama serve
    
    ✓ Press Ctrl+C to stop the server
    """)
    
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=True
    )
