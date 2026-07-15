# 🚀 Deployment & Startup Guide

## Project: Constraint-Based Problem Solver
## Status: ✅ READY TO DEPLOY

---

## 📦 Project Contents

Your project is now complete with all necessary files:

### Python Backend
- ✅ `app.py` - Flask web application
- ✅ `config.py` - Configuration management  
- ✅ `llm_handler.py` - LLM/Ollama integration
- ✅ `prompt_engineer.py` - 7 prompt engineering techniques

### Web Frontend
- ✅ `templates/index.html` - Web UI interface
- ✅ `static/style.css` - Professional styling
- ✅ `static/script.js` - Frontend interactivity

### Configuration & Setup
- ✅ `requirements.txt` - Python dependencies
- ✅ `.env.example` - Environment configuration template
- ✅ `.gitignore` - Git version control rules
- ✅ `run.bat` - Windows quick start script
- ✅ `run.sh` - Unix quick start script

### Documentation (Complete)
- ✅ `README.md` - Full documentation & reference
- ✅ `QUICK_START.md` - 5-minute setup guide
- ✅ `EXAMPLES.md` - 20+ example prompts
- ✅ `PROJECT_STRUCTURE.md` - File reference
- ✅ `DEPLOYMENT.md` - This guide

---

## ⚡ Quick Start (Windows)

```powershell
# Step 1: Install Ollama
# Download from https://ollama.ai and run installer

# Step 2: Open PowerShell and navigate to project
cd "d:\Downloads\Prompt Engineering\Project"

# Step 3: Start Ollama (in new PowerShell window)
ollama serve

# Step 4: Pull a model (in another PowerShell window)
ollama pull llama2

# Step 5: Run the application
.\run.bat

# Step 6: Access in browser
# http://localhost:5000
```

---

## ⚡ Quick Start (Mac/Linux)

```bash
# Step 1: Install Ollama
brew install ollama  # Mac
# Or download from https://ollama.ai for Linux

# Step 2: Navigate to project
cd ~/Downloads/Prompt\ Engineering/Project

# Step 3: Start Ollama (in new terminal)
ollama serve

# Step 4: Pull a model (in another terminal)
ollama pull llama2

# Step 5: Run the application
chmod +x run.sh
./run.sh

# Step 6: Access in browser
# http://localhost:5000
```

---

## 📋 Prerequisites

### System Requirements
- **RAM**: 4GB minimum (8GB recommended)
- **Disk**: 5GB+ for LLM models
- **OS**: Windows, Mac, or Linux
- **Browser**: Any modern browser (Chrome, Firefox, Safari, Edge)

### Required Software
- **Python**: 3.8 or higher
- **Ollama**: Latest version
- **Internet**: For initial setup only

### Verify Prerequisites

```bash
# Check Python
python --version          # Windows
python3 --version        # Mac/Linux

# Check if pip works
pip --version

# Check if Git is available (optional)
git --version
```

---

## 🔧 Manual Installation

If `run.bat`/`run.sh` don't work, follow these steps:

### 1. Create Virtual Environment
```bash
# Windows
python -m venv venv
.\venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Start Ollama
```bash
# In a separate terminal
ollama serve
```

### 4. Pull a Model
```bash
# In another terminal
ollama pull llama2
```

### 5. Run Flask App
```bash
python app.py
```

### 6. Access Application
Open browser to: `http://localhost:5000`

---

## 🛠️ Common Issues & Solutions

### Issue: "Ollama not found"
```
Error: 'ollama' is not recognized
Solution:
1. Install Ollama from https://ollama.ai
2. Restart Terminal/PowerShell
3. Try again: ollama serve
```

### Issue: "ModuleNotFoundError: No module named 'flask'"
```
Error: No module named 'flask'
Solution:
1. Activate virtual environment: .\venv\Scripts\activate
2. Install dependencies: pip install -r requirements.txt
3. Try running app again
```

### Issue: "Port 5000 in use"
```
Error: Address already in use
Solution 1: Change port in app.py:
  app.run(port=5001, debug=True)
  
Solution 2: Kill process using port:
  Windows: taskkill /PID [PID] /F
  Mac/Linux: kill -9 [PID]
```

### Issue: "Cannot connect to LLM service"
```
Error: Connection refused
Solution:
1. Make sure Ollama is running: ollama serve
2. Keep that terminal open
3. Refresh browser page
4. Check status at app (green indicator)
```

### Issue: "No models available"
```
Error: No models found
Solution:
1. Pull a model: ollama pull llama2
2. Wait for download to complete
3. Refresh browser page
4. Select model from dropdown
```

---

## 📊 Available LLM Models

### Quick Comparison

| Model | Size | Speed | Best For | Download |
|-------|------|-------|----------|----------|
| **orca-mini** | 1.3GB | ⚡⚡⚡ | Quick tests | `ollama pull orca-mini` |
| **mistral** | 4GB | ⚡⚡ | General use | `ollama pull mistral` |
| **neural-chat** | 4GB | ⚡⚡ | Conversations | `ollama pull neural-chat` |
| **llama2** | 3.8GB | ⚡ | Balanced | `ollama pull llama2` |
| **llama2:13b** | 7GB | 🐢 | Complex tasks | `ollama pull llama2:13b` |

**Recommended for beginners**: `mistral` or `orca-mini`

---

## 🎯 First-Time Usage Guide

### 1. Welcome Page
- You'll see status indicator (green = ready)
- View technique descriptions
- See configuration options

### 2. Try These First

**Prompt 1** (Basic):
```
Question: "What is artificial intelligence?"
Technique: Basic
```

**Prompt 2** (Chain of Thought):
```
Question: "How do I learn a programming language?"
Technique: Chain of Thought
```

**Prompt 3** (Few-Shot):
```
Question: "Classify: 'I love this movie!'"
Technique: Few-Shot
```

### 3. Explore Features
- 📝 Try different techniques
- 🎛️ Adjust temperature slider
- 📚 Check session history
- 💾 Save responses to file
- 📋 Copy responses

---

## 🔐 Security Notes

### For Development
- Current app uses default Flask settings
- Secret key is set in config.py
- CORS is enabled for localhost

### For Production (if needed)
1. Change `SECRET_KEY` in `config.py`
2. Set `DEBUG = False`
3. Use HTTPS/SSL
4. Add authentication
5. Use production WSGI server (Gunicorn)
6. Set up proper database

---

## 📈 Performance Optimization

### If Running Slow
1. **Reduce response length**: Set `LLM_MAX_TOKENS` to 256 in config.py
2. **Use faster model**: Switch to `mistral` or `orca-mini`
3. **Close other apps**: Free up RAM
4. **Restart Ollama**: Fresh session
5. **Check disk space**: Ensure 1GB+ free

### If Low Memory
```python
# Edit config.py
LLM_MAX_TOKENS = 256  # Instead of 512
```

Then use:
- `orca-mini` model
- Keep 1-2 browser tabs open
- Close unnecessary applications

---

## 🧪 Testing

### Verify Installation
```bash
# 1. Test Python
python -c "import flask; print('Flask OK')"

# 2. Test Ollama connection
curl http://localhost:11434/api/tags

# 3. Test app startup
python app.py
# Should see: "Running on http://127.0.0.1:5000"
```

### Test Web Interface
1. Open http://localhost:5000
2. Check green status indicator
3. Try generating a response
4. Verify response appears
5. Test saving response

---

## 📚 Documentation Quick Links

- **QUICK_START.md** - 5-minute setup
- **README.md** - Full reference
- **EXAMPLES.md** - Prompt examples
- **PROJECT_STRUCTURE.md** - File reference
- **DEPLOYMENT.md** - This guide

---

## 🎓 Learning Path

### Beginner
1. Try Basic technique with simple questions
2. Explore session history
3. Read EXAMPLES.md

### Intermediate  
1. Try Chain of Thought for complex problems
2. Adjust temperature to see difference
3. Use Few-Shot with your own examples
4. Compare different techniques

### Advanced
1. Combine techniques for best results
2. Create constraint-based prompts
3. Use Role-Play for specialized tasks
4. Build custom prompt patterns

---

## 🚀 Advanced Features

### API Usage Example
```bash
curl -X POST http://localhost:5000/api/generate \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "What is machine learning?",
    "technique": "cot",
    "model": "llama2",
    "temperature": 0.7
  }'
```

### Batch Processing
```python
# In a Python script
import requests

prompts = [
    "What is Python?",
    "What is JavaScript?",
    "What is Go?"
]

for prompt in prompts:
    response = requests.post(
        'http://localhost:5000/api/generate',
        json={'prompt': prompt, 'technique': 'basic'}
    )
    print(response.json())
```

---

## 🔄 Stopping the Application

### Clean Shutdown
- Press `Ctrl+C` in Flask terminal
- Press `Ctrl+C` in Ollama terminal

### If Stuck
```bash
# Find and kill process
Windows: tasklist | findstr python
         taskkill /PID [number] /F

Mac/Linux: ps aux | grep python
           kill -9 [PID]
```

---

## 📞 Support Resources

### If You Get Stuck
1. **Check QUICK_START.md** - Most common issues covered
2. **Check troubleshooting in README.md** - Detailed solutions
3. **Review EXAMPLES.md** - See how to use properly
4. **Check Flask logs** - Terminal output
5. **Check Ollama logs** - Ollama terminal output

### Debug Mode
To see detailed errors:
```python
# Edit app.py, last line:
app.run(
    host='0.0.0.0',
    port=5000,
    debug=True        # Already enabled
)
```

### Browser Developer Tools
Press `F12` in browser to:
- Check console for JavaScript errors
- Monitor network requests
- View HTML structure
- Debug CSS issues

---

## ✅ Success Checklist

- [ ] Ollama installed
- [ ] Model downloaded (`llama2` recommended)
- [ ] Virtual environment created
- [ ] Dependencies installed
- [ ] Flask app starts without errors
- [ ] Browser opens to http://localhost:5000
- [ ] Green status indicator shows
- [ ] Can generate first response
- [ ] Response displays correctly
- [ ] Can save/copy response

**If all checked: You're ready to go! 🎉**

---

## 🎯 Next Steps

1. **Explore Techniques**: Try each of the 7 techniques
2. **Read Examples**: See well-crafted prompts in EXAMPLES.md
3. **Experiment**: Combine techniques for best results
4. **Customize**: Modify config and techniques
5. **Share**: Use with friends or colleagues

---

## 📝 Notes

- **Sessions are temporary**: History cleared when app restarts
- **Models are cached**: First use of a model is slower
- **Responses vary**: Same prompt may give different results
- **Temperature matters**: Adjust for consistency vs creativity

---

## 🎓 Learning Resources

- [Prompt Engineering Guide](https://platform.openai.com/docs/guides/prompt-engineering)
- [Ollama Documentation](https://github.com/ollama/ollama)
- [Flask Documentation](https://flask.palletsprojects.com)
- [Chain of Thought Paper](https://arxiv.org/abs/2201.11903)

---

## 🎉 Congratulations!

You now have a fully-functional, production-quality prompt engineering application!

**Start exploring**: http://localhost:5000

---

**Questions? See README.md FAQ section**

**Enjoy! 🚀**
