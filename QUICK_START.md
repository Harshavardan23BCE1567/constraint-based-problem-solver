# Quick Start Guide - 5 Minutes to Running

## 🎯 Quick Setup

### Windows

1. **Install Ollama**
   - Download: https://ollama.ai
   - Run installer and complete installation

2. **Start Ollama** (keep this window open)
   ```
   ollama serve
   ```

3. **Pull a Model** (in new terminal)
   ```
   ollama pull llama2
   ```
   (First time: ~5-10 minutes download)

4. **Start the App** (in project folder)
   ```
   run.bat
   ```

5. **Open Browser**
   - http://localhost:5000

### Mac/Linux

1. **Install Ollama**
   ```bash
   # Using Homebrew (Mac)
   brew install ollama
   
   # Linux: Download from https://ollama.ai
   ```

2. **Start Ollama**
   ```bash
   ollama serve
   ```

3. **Pull a Model** (new terminal)
   ```bash
   ollama pull llama2
   ```

4. **Start the App**
   ```bash
   chmod +x run.sh
   ./run.sh
   ```

5. **Open Browser**
   - http://localhost:5000

---

## 🚀 Basic Usage

### Step 1: Ask a Question
```
Enter: "What is machine learning and how does it differ from AI?"
```

### Step 2: Choose a Technique
- **Basic**: Direct question - get immediate response
- **Chain of Thought**: Break it down step-by-step
- **Few-Shot**: Provide examples first
- **Constraint-Based**: Apply specific rules
- **Role-Play**: Model acts as an expert

### Step 3: Adjust Creativity
- Temperature slider:
  - Left (0.0): Factual, consistent
  - Right (1.0): Creative, varied

### Step 4: Generate & View
- Click "Generate Response"
- See response and key points
- Save or copy the result

---

## 💡 Example Prompts to Try

### 1. Basic Problem Solving
```
Topic: Beginner's Guide to Data Science
Technique: Chain of Thought
```

### 2. Creative Writing
```
Topic: Write a short story about a time traveler
Technique: Role-Play (as a creative writer)
Temperature: 0.8
```

### 3. Learning Concepts
```
Topic: Explain quantum computing in simple terms
Technique: Few-Shot
```

### 4. Business Decision
```
Topic: How should a startup decide between cloud providers?
Technique: Constraint-Based
```

### 5. Technical Problem
```
Topic: Debug this Python error: [paste error]
Technique: Chain of Thought
```

---

## 🤖 Available Models

| Model | Size | Speed | Best For |
|-------|------|-------|----------|
| llama2 | 3.8B | Slow | General purpose |
| mistral | 7B | Fast | Quick responses |
| neural-chat | 7B | Fast | Conversations |
| orca-mini | 3B | Very Fast | Limited resources |
| llama2:13b | 7B | Medium | Better reasoning |

**To switch models:**
1. Run: `ollama pull mistral`
2. Refresh app page
3. Select new model from dropdown

---

## ⚡ Performance Optimization

### If app is slow:
1. **Use smaller model**: `ollama pull orca-mini`
2. **Close other apps**: Free up RAM
3. **Lower max_tokens**: Edit config.py
4. **Restart Ollama**: Fresh session

### If you get out of memory:
1. Close unnecessary applications
2. Use `mistral` or `orca-mini` instead
3. Reduce token limit to 256

### If responses are poor quality:
1. Try different technique
2. Adjust temperature (0.5-0.7 is usually good)
3. Be more specific in your question
4. Try a larger model

---

## 🐛 Troubleshooting

### "Cannot connect to LLM service"
```
Error: Connection refused
Solution: 
  1. Open new terminal
  2. Run: ollama serve
  3. Keep it running while using the app
```

### "No models available"
```
Error: No models found
Solution:
  1. Open new terminal
  2. Run: ollama pull llama2
  3. Wait for download to complete
  4. Refresh browser
```

### "Port 5000 already in use"
```
Error: Port 5000 in use
Solution:
  1. Edit app.py
  2. Change: app.run(port=5001, debug=True)
  3. Access: http://localhost:5001
```

### "Out of memory"
```
Error: Memory limit exceeded
Solution:
  1. Ollama > Settings > Resources
  2. Or use smaller model
  3. Or limit max_tokens to 256
```

---

## 📚 Example Questions by Technique

### Chain of Thought (CoT)
"If Alice has 3 apples and Bob has twice as many, and they combine and split equally, how many does each have?"

### Few-Shot Learning
"Here are examples... Now answer this question..."

### Constraint-Based
"Help me plan a 500-word essay about climate change, keeping it informative and non-political."

### Role-Play
"As a cybersecurity expert, explain how to keep a website secure."

### Structured Output
"List 3 advantages of working remotely."

---

## 🎓 Learning Tips

1. **Experiment**: Try different techniques on same question
2. **Compare Results**: See how technique affects answer
3. **Refine Questions**: Be more specific for better answers
4. **Save Examples**: Use history to build your own prompt database
5. **Iterate**: Improve questions based on responses

---

## 📞 Need Help?

1. **Check README.md**: Full documentation
2. **Check status indicator**: Top right shows if LLM is connected
3. **Test connection**: Refresh page to check Ollama status
4. **Look at browser console**: F12 → Console tab for errors
5. **Check Ollama logs**: Terminal where ollama serve runs

---

## ✅ Success Checklist

- [ ] Ollama installed and running
- [ ] Model pulled (llama2 or other)
- [ ] Flask app started
- [ ] Browser shows http://localhost:5000
- [ ] Status shows 🟢 LLM Service Connected
- [ ] Model dropdown populated
- [ ] Generated first response

**Congratulations! You're ready to explore prompt engineering! 🚀**

---

## 🔗 Useful Links

- Ollama: https://ollama.ai
- Flask: https://flask.palletsprojects.com
- Prompt Engineering: https://platform.openai.com/docs/guides/prompt-engineering
- Chain of Thought: https://arxiv.org/abs/2201.11903
- Few-Shot Learning: https://arxiv.org/abs/2005.14165

---

Happy exploring! 🤖✨
