# Constraint-Based Problem Solver

A sophisticated web application that combines prompt engineering techniques with a locally-hosted Large Language Model (LLM) to solve complex problems. Built with Flask and featuring advanced prompting strategies.

## 🎯 Project Overview

This application demonstrates the powerful combination of:
- **Local LLM Integration**: Uses Ollama for running LLMs locally without cloud dependencies
- **Prompt Engineering**: Multiple sophisticated prompting techniques
- **Web Interface**: Clean, intuitive Flask-based UI
- **Real-time Interaction**: Instant feedback and response generation

## 📋 Features

### Prompt Engineering Techniques

1. **Basic Prompting**: Direct prompt-to-LLM interaction
2. **Chain of Thought (CoT)**: Step-by-step problem decomposition
3. **Few-Shot Learning**: Learning from provided examples
4. **Constraint-Based**: Applying specific rules and constraints
5. **Role-Play**: Model assumes a specific persona or role
6. **Structured Output**: Enforces specific response formats
7. **Adversarial**: Considers counterarguments and challenges

### Application Features

- 🤖 Real-time LLM response generation
- 📊 Session history with persistent storage
- 🎛️ Adjustable temperature for response creativity
- 📈 Multiple LLM model support
- 💾 Export responses to files
- 📋 Copy responses to clipboard
- ⚡ Live LLM service status monitoring
- 🎨 Beautiful, responsive UI
- 🔄 Automatic history loading

## 🛠️ Prerequisites

### Required Software

- **Python 3.8+**: Programming language
- **Ollama**: Local LLM runtime (https://ollama.ai)
- **pip**: Python package manager

### System Requirements

- 4GB+ RAM (8GB+ recommended)
- 5GB+ disk space for LLM model
- Internet connection for initial setup

## 📦 Installation

### Step 1: Install Ollama

Download and install Ollama from: https://ollama.ai

### Step 2: Clone/Setup Project

```bash
# Navigate to project directory
cd "d:\Downloads\Prompt Engineering\Project"
```

### Step 3: Create Virtual Environment

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Windows (CMD):**
```cmd
python -m venv venv
venv\Scripts\activate.bat
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Pull LLM Model

Open a new terminal and run Ollama:

```bash
ollama serve
```

In another terminal, pull a model:

```bash
# For Llama2 (7B, ~4GB)
ollama pull llama2

# Or use alternatives:
ollama pull mistral      # Faster, lighter
ollama pull neural-chat  # Good for dialogue
ollama pull orca-mini    # Good for reasoning
```

## 🚀 Running the Application

### Step 1: Start Ollama

```bash
ollama serve
```

Keep this running in a separate terminal. You should see:
```
serving on 127.0.0.1:11434
```

### Step 2: Start Flask Application

In your project directory (with virtual environment activated):

```bash
python app.py
```

You should see:
```
╔════════════════════════════════════════════════════════╗
║   Constraint-Based Problem Solver - Local LLM App      ║
╚════════════════════════════════════════════════════════╝

📍 Application running at: http://localhost:5000
🤖 LLM Service URL: http://localhost:11434
🎯 Default Model: llama2

✓ Press Ctrl+C to stop the server
```

### Step 3: Access the Web Interface

Open your browser and navigate to:
```
http://localhost:5000
```

## 💡 Usage Guide

### Basic Workflow

1. **Enter Your Question**: Type your problem or question in the input area
2. **Select Technique**: Choose a prompt engineering technique from the dropdown
3. **Adjust Settings**: 
   - Select LLM model from available options
   - Adjust temperature slider (0 = deterministic, 1 = creative)
4. **Generate Response**: Click "Generate Response" or press Ctrl+Enter
5. **Review Results**: View response, key points, and metadata
6. **Save or Copy**: Export response to file or clipboard

### Prompt Engineering Techniques Explained

#### Chain of Thought (CoT)
Best for: Complex reasoning, math, logic puzzles
- Breaks problem into steps
- Encourages logical thinking
- Better for multi-step problems

Example:
```
Problem: If a train travels 60km/h for 2 hours, then 40km/h for 1 hour, how far did it travel?

CoT Approach:
1. Understand: We have two segments of travel
2. Calculate first segment: 60km/h × 2h = 120km
3. Calculate second segment: 40km/h × 1h = 40km
4. Total: 120km + 40km = 160km
```

#### Few-Shot Learning
Best for: Tasks with specific format requirements, new domains
- Provides examples of expected output
- Guides model behavior
- Improves consistency

#### Constraint-Based
Best for: Ensuring specific criteria are met
- Defines rules and constraints
- Limits response scope
- Ensures compliance

#### Role-Play
Best for: Creative tasks, specialized perspectives
- Asks model to adopt a role (engineer, poet, teacher, etc.)
- Improves domain-specific responses
- Adds personality to answers

## ⚙️ Configuration

### Environment Variables

Create a `.env` file in the project root:

```env
# Flask Configuration
FLASK_ENV=development
SECRET_KEY=your-secret-key-here

# LLM Configuration
LLM_MODEL=llama2
LLM_API_URL=http://localhost:11434
LLM_TEMPERATURE=0.7
LLM_MAX_TOKENS=512
```

### Model Configuration

Edit `config.py` to change:
- Default LLM model
- API endpoint
- Temperature settings
- Maximum token length

## 📊 Project Structure

```
Project/
├── app.py                  # Flask application
├── config.py              # Configuration settings
├── llm_handler.py         # LLM API interactions
├── prompt_engineer.py     # Prompt engineering techniques
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── templates/
│   └── index.html        # Web interface
└── static/
    ├── style.css         # Styling
    └── script.js         # Frontend logic
```

## 🔧 Troubleshooting

### Problem: "LLM service is not available"

**Solution:**
1. Ensure Ollama is installed: `ollama --version`
2. Start Ollama: `ollama serve`
3. Verify connection: `curl http://localhost:11434/api/tags`

### Problem: No models available

**Solution:**
```bash
ollama pull llama2
# Wait for download to complete (can be 10-30 minutes)
```

### Problem: Application runs slowly

**Solutions:**
- Check available RAM (minimum 4GB)
- Use a smaller model: `ollama pull orca-mini`
- Reduce max_tokens in config.py
- Close other applications

### Problem: Out of memory errors

**Solutions:**
1. Use a smaller model
2. Clear Ollama cache: `ollama list` then `ollama rm model-name`
3. Increase system RAM or enable swap

### Problem: Port 5000 or 11434 already in use

**Solution for Port 5000:**
```python
# Edit app.py, last line:
app.run(port=5001, debug=True)  # Change to different port
```

**Solution for Port 11434:**
```bash
# Start Ollama on different port
OLLAMA_HOST=127.0.0.1:11435 ollama serve
```

## 📈 Performance Tips

### For Better Responses

1. **Be Specific**: More detailed prompts yield better results
2. **Use Constraints**: Define what you want clearly
3. **Try Different Techniques**: Compare results with different methods
4. **Adjust Temperature**: 
   - Lower (0.3-0.5): More consistent, factual
   - Higher (0.7-0.9): More creative, varied

### For Faster Performance

1. **Use Smaller Models**: orca-mini, neural-chat
2. **Reduce Tokens**: Limit max_tokens in config
3. **Increase RAM**: Minimum 8GB recommended
4. **Use GPU**: Ollama supports GPU acceleration

## 🚀 Advanced Usage

### Using Different Models

```bash
# List installed models
ollama list

# Pull alternates
ollama pull mistral
ollama pull neural-chat
ollama pull llama2-7b-chat

# Pull specific version
ollama pull llama2:13b  # 13B parameter version
```

### Custom Prompt Techniques

Edit `prompt_engineer.py` to add custom techniques:

```python
@staticmethod
def create_custom_prompt(user_input: str) -> str:
    """Your custom technique"""
    return f"""Custom prompt template:
    
{user_input}

Your response:"""
```

### API Integration

The Flask app provides REST endpoints:

```bash
# Check health
curl http://localhost:5000/api/health

# Get models
curl http://localhost:5000/api/models

# Generate response
curl -X POST http://localhost:5000/api/generate \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "What is machine learning?",
    "technique": "cot",
    "model": "llama2",
    "temperature": 0.7
  }'
```

## 📚 Learning Resources

### Prompt Engineering

- OpenAI Prompt Engineering Guide: https://platform.openai.com/docs/guides/prompt-engineering
- Anthropic Prompt Engineering: https://docs.anthropic.com/en/docs/build-a-claude-app/prompt-engineering
- Chain of Thought Paper: https://arxiv.org/abs/2201.11903

### Local LLMs

- Ollama Documentation: https://github.com/ollama/ollama
- Available Models: https://ollama.ai/library

## 🤝 Contributing

Suggestions for improvements:

1. Add more prompt engineering techniques
2. Implement database for persistent history
3. Add user authentication
4. Create API documentation
5. Build batch processing features
6. Add response comparison tools

## 📝 License

This project is provided as-is for educational and research purposes.

## 🎓 Educational Value

This project demonstrates:

- ✅ Python web development with Flask
- ✅ API integration and HTTP requests
- ✅ Prompt engineering best practices
- ✅ Local LLM deployment
- ✅ Frontend-backend communication
- ✅ Responsive web design
- ✅ Session management
- ✅ Error handling and validation

## ❓ FAQ

**Q: Can I use cloud LLMs instead of local?**
A: Yes, modify `llm_handler.py` to use OpenAI, Claude, or other APIs.

**Q: What's the best technique for my use case?**
A: Experiment! No single best technique - depends on your problem.

**Q: How much disk space for models?**
A: Typically 4-13GB depending on model size.

**Q: Can I run this on a Mac?**
A: Yes! Ollama supports macOS. Everything else is platform-independent.

**Q: Can I use this in production?**
A: Needs modifications: add database, authentication, scaling, monitoring.

## 📞 Support

For issues:
1. Check troubleshooting section above
2. Review Flask and Ollama logs
3. Verify all prerequisites are installed
4. Test with smaller models first

---

**Happy Problem Solving! 🚀**
