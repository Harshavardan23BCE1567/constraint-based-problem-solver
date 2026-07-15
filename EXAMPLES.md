# Example Prompts & Use Cases

This document provides curated examples for different prompting techniques and use cases.

## 🎯 Problem-Solving Examples

### Example 1: Learning Concept (Chain of Thought)

**Technique**: Chain of Thought
**Temperature**: 0.5 (factual)
**Model**: Any

**Prompt**:
```
Explain how photosynthesis works in plants.
```

**Expected Output**:
- Step-by-step breakdown
- Clear logical progression
- Scientific accuracy

---

### Example 2: Creative Writing (Role-Play)

**Technique**: Role-Play (as a novelist)
**Temperature**: 0.8 (creative)
**Model**: Any

**Prompt**:
```
Write the opening paragraph of a mystery novel set in Victorian London.
```

**Expected Output**:
- Atmospheric writing
- Period-appropriate language
- Engaging hook

---

### Example 3: Technical Problem (Chain of Thought)

**Technique**: Chain of Thought
**Temperature**: 0.3 (precise)
**Model**: Any

**Prompt**:
```
I'm getting a "TypeError: unsupported operand type(s) for +: 'int' and 'str'" 
error in my Python code. Walk me through how to debug this.
```

**Expected Output**:
- Root cause analysis
- Debugging steps
- Solution code

---

### Example 4: Learning Format (Few-Shot)

**Technique**: Few-Shot Learning
**Temperature**: 0.4
**Model**: Any

**Prompt**:
```
Example 1:
Q: What is photosynthesis?
A: Photosynthesis is a process where plants use light to convert CO2 and water into glucose and oxygen.

Example 2:
Q: What are mitochondria?
A: Mitochondria are cellular organelles that generate ATP through cellular respiration, powering the cell.

Now please explain in the same format: What are ribosomes?
```

---

### Example 5: Decision-Making (Constraint-Based)

**Technique**: Constraint-Based
**Temperature**: 0.6
**Model**: Any

**Prompt**:
```
Should I learn Python or JavaScript first?

Constraints:
- I want to be a web developer
- I have 3 months of free time
- I learn best by doing projects
- Budget is limited
```

---

## 💼 Business Use Cases

### Market Analysis
```
Technique: Chain of Thought
Prompt: Analyze the pros and cons of expanding our business to the European market.
```

### Customer Support
```
Technique: Role-Play (as support agent) + Few-Shot
Prompt: [Provide examples of good responses] 
Now handle this complaint: [customer issue]
```

### Content Creation
```
Technique: Role-Play (as content writer)
Prompt: Write 5 LinkedIn posts about the benefits of machine learning for small businesses.
```

### Project Planning
```
Technique: Constraint-Based + Chain of Thought
Prompt: Create a project timeline for launching an e-commerce website.
Constraints:
- 8-week deadline
- Team of 3 developers
- Budget: $50,000
- Must include user testing
```

---

## 🎓 Educational Use Cases

### Student Tutoring
```
Technique: Few-Shot + Constraint-Based
Prompt: I'm a struggling calculus student. Explain derivatives 
using simple examples and analogies.

Constraints:
- No complex notation initially
- Give real-world examples
- Provide practice problems
```

### Language Learning
```
Technique: Role-Play (as language teacher)
Prompt: I'm learning Spanish. Teach me how to order food at a restaurant.
Include: Vocabulary, phrases, pronunciation tips.
```

### Research
```
Technique: Constraint-Based
Prompt: Summarize the latest AI trends in 5 key points.

Constraints:
- Focus on practical applications
- Exclude hype
- Include specific examples
- Keep each point to 2-3 sentences
```

---

## 🚀 Advanced Prompt Engineering Techniques

### Technique Comparison Template

Try the same question with different techniques:

```
Question: "How can I improve my productivity as a software developer?"

Basic:
Just ask directly

Chain of Thought:
Walk me through the steps to improve coding productivity

Few-Shot:
Here are 3 examples of productive developers. What's common?

Constraint-Based:
List productivity strategies given these constraints:
- Work from home
- Using open source tools only
- Focused on code quality

Role-Play:
As a Goofy senior developer, what productivity tips would you give?

Adversarial:
Argue both sides: Is productivity focus actually helpful?
```

---

## 📊 Tips by Domain

### Writing & Content
- **Best Technique**: Role-Play + Few-Shot
- **Temperature**: 0.7-0.9 (creative)
- **Tip**: Provide style examples

### Programming & Technical
- **Best Technique**: Chain of Thought
- **Temperature**: 0.3-0.5 (precise)
- **Tip**: Include error messages

### Business & Analysis
- **Best Technique**: Constraint-Based + Chain of Thought
- **Temperature**: 0.5-0.6 (balanced)
- **Tip**: Define clear constraints

### Learning & Education
- **Best Technique**: Few-Shot + Role-Play
- **Temperature**: 0.6-0.7 (engaging)
- **Tip**: Break down complex topics

### Creative & Brainstorming
- **Best Technique**: Role-Play + Adversarial
- **Temperature**: 0.8-0.9 (creative)
- **Tip**: Challenge assumptions

---

## 🎯 Advanced Patterns

### Pattern 1: Iterative Refinement
```
First: "Explain cloud computing"
Then: "Now explain in one paragraph"
Then: "Make it suitable for a 5-year-old"
```

### Pattern 2: Expert Simulation
```
Technique: Role-Play (as 3 experts)
"Give me perspectives from:
1. A cloud architect
2. A security expert  
3. A cost analyst"
```

### Pattern 3: Constraint Layering
```
"Summarize machine learning, but:
1. First constraint: Use only 3 sentences
2. Next: Use no technical jargon
3. Finally: Include one analogy"
```

### Pattern 4: Comparative Analysis
```
"Compare Python vs JavaScript for:
- Learning curve
- Job market
- Real-world applications
- Performance"
```

---

## 📈 Performance Metrics by Model

### Llama 2
- **Speed**: Medium
- **Quality**: High
- **Best for**: General purpose
- **Example**: "Explain artificial intelligence"

### Mistral
- **Speed**: Fast
- **Quality**: Good
- **Best for**: Quick responses
- **Example**: "Summarize [topic]"

### Neural Chat
- **Speed**: Very Fast
- **Quality**: Good for conversation
- **Best for**: Chat scenarios
- **Example**: "How do I...?"

### Orca Mini
- **Speed**: Very Fast
- **Quality**: Fair
- **Best for**: Limited resources
- **Example**: "Simple questions"

---

## 🔍 Debugging Your Prompts

If results aren't satisfactory:

1. **Increase specificity**: Add more detail
2. **Change technique**: Try another method
3. **Adjust temperature**: 
   - Too robotic? Increase temperature
   - Too random? Decrease temperature
4. **Provide examples**: Use few-shot
5. **Add constraints**: Be more specific
6. **Try different model**: Use alternative
7. **Refactor question**: Ask differently

---

## 💾 Saving Your Best Prompts

Use the session history to:
1. Save responses to file
2. Copy responses to clipboard
3. Build your own prompt library
4. Reference past solutions

---

## 🎓 Learning Resources

### Try These Exercises

1. **Technique Comparison**
   - Ask same question 5 different ways
   - Compare results
   - Note differences

2. **Progressive Refinement**
   - Get initial response
   - Ask for shorter version
   - Ask for beginner-friendly version

3. **Expert Perspectives**
   - Use Role-Play for different views
   - Get biased and unbiased responses
   - Compare approaches

4. **Constraint Exploration**
   - Ask without constraints
   - Add constraints one by one
   - See how output changes

---

## 📞 Need More Examples?

Try these input terms to test the system:
- Machine learning
- Quantum computing
- Climate change
- Nutrition
- History
- Philosophy
- Programming
- Business

Customize with your domain of interest!

---

Happy experimenting! 🚀
