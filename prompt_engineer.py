"""
Prompt Engineering Techniques and Utilities
Demonstrates various advanced prompting strategies
"""
from typing import Dict, List, Any


class PromptEngineer:
    """Collection of prompt engineering techniques"""
    
    @staticmethod
    def create_basic_prompt(user_input: str) -> str:
        """
        Basic prompt - direct user input
        """
        return user_input
    
    @staticmethod
    def create_chain_of_thought_prompt(user_input: str) -> str:
        """
        Chain of Thought (CoT) - Breaking down the problem into steps
        Encourages the model to think through problems step by step
        """
        return f"""Please think through this problem step by step:

{user_input}

Let's break it down:
1. First, let's understand what we're asked to do
2. Then, let's think about the key components involved
3. Next, let's work through the logic
4. Finally, let's arrive at the conclusion

Your response:"""
    
    @staticmethod
    def create_few_shot_prompt(user_input: str) -> str:
        """
        Few-shot Learning - Provide examples before the main task
        This helps the model understand the expected format and reasoning
        """
        return f"""Here are some examples of how to approach similar problems:

Example 1:
Question: What is 2 + 2?
Answer: Let me think about this. 2 objects plus 2 objects equals 4 objects total. So 2 + 2 = 4.

Example 2:
Question: What is the capital of France?
Answer: France is a country in Western Europe. Its capital and largest city is Paris.

Now, please answer this question in a similar format:
{user_input}

Answer:"""
    
    @staticmethod
    def create_constraint_based_prompt(user_input: str, constraints: List[str] = None) -> str:
        """
        Constraint-Based Prompting - Provide specific constraints and rules
        Helps ensure responses meet specific criteria
        """
        constraints = constraints or [
            "Be concise and clear",
            "Provide accurate information",
            "Structure your response logically"
        ]
        
        constraint_text = "\n".join(f"- {c}" for c in constraints)
        
        return f"""Please answer the following question while adhering to these constraints:

Constraints:
{constraint_text}

Question: {user_input}

Response:"""
    
    @staticmethod
    def create_role_play_prompt(user_input: str, role: str = "helpful assistant") -> str:
        """
        Role-play Prompting - Ask the model to assume a specific role
        This can improve response quality and relevance
        """
        return f"""Assume the role of a {role}.

As a {role}, please respond to the following:
{user_input}

Your response as {role}:"""
    
    @staticmethod
    def create_structured_output_prompt(user_input: str) -> str:
        """
        Structured Output Prompting - Request specific output format
        Useful for consistent, parseable responses
        """
        return f"""Please answer the following question and structure your response as follows:

SUMMARY: (2-3 sentences)
KEY_POINTS: (3-5 bullet points)
CONCLUSION: (1-2 sentences)

Question: {user_input}

Response:"""
    
    @staticmethod
    def create_adversarial_prompt(user_input: str) -> str:
        """
        Adversarial Prompting - Challenge assumptions and consider counterarguments
        Promotes critical thinking
        """
        return f"""Please answer the following question, but also consider potential counterarguments:

Question: {user_input}

Please provide:
1. Your main answer
2. Possible counterarguments
3. How you would address those counterarguments

Response:"""
    
    @staticmethod
    def create_prompt_by_technique(user_input: str, technique: str, **kwargs) -> str:
        """
        Create a prompt based on selected technique
        
        Args:
            user_input: The user's question or task
            technique: The prompting technique to use
            **kwargs: Additional parameters (e.g., role, constraints)
            
        Returns:
            Formatted prompt string
        """
        technique_map = {
            'basic': PromptEngineer.create_basic_prompt,
            'cot': PromptEngineer.create_chain_of_thought_prompt,
            'few_shot': PromptEngineer.create_few_shot_prompt,
            'constraint_based': PromptEngineer.create_constraint_based_prompt,
            'role_play': PromptEngineer.create_role_play_prompt,
            'structured': PromptEngineer.create_structured_output_prompt,
            'adversarial': PromptEngineer.create_adversarial_prompt,
        }
        
        if technique not in technique_map:
            return PromptEngineer.create_basic_prompt(user_input)
        
        prompt_func = technique_map[technique]
        
        # Special handling for prompts with additional parameters
        if technique == 'role_play' and 'role' in kwargs:
            return prompt_func(user_input, role=kwargs['role'])
        elif technique == 'constraint_based' and 'constraints' in kwargs:
            return prompt_func(user_input, constraints=kwargs['constraints'])
        else:
            return prompt_func(user_input)
    
    @staticmethod
    def get_technique_description(technique: str) -> str:
        """Get description of a prompting technique"""
        descriptions = {
            'basic': 'Simple direct prompt - passes your input directly to the LLM',
            'cot': 'Chain of Thought - breaks down problems into step-by-step reasoning',
            'few_shot': 'Few-shot Learning - provides examples to guide the model',
            'constraint_based': 'Constraint-based - applies specific rules and constraints',
            'role_play': 'Role-play - asks the model to assume a specific role',
            'structured': 'Structured Output - requests responses in a specific format',
            'adversarial': 'Adversarial - considers counterarguments and challenges',
        }
        return descriptions.get(technique, 'Unknown technique')


class ResponseProcessor:
    """Process and format LLM responses"""
    
    @staticmethod
    def extract_key_points(response: str) -> List[str]:
        """Extract key points from response"""
        lines = response.split('\n')
        key_points = []
        for line in lines:
            line = line.strip()
            if not line:
                continue
            if line.startswith('-') or line.startswith('•') or (line and line[0].isdigit()):
                key_points.append(line.lstrip('-•0123456789. '))
        return key_points if key_points else [response]
    
    @staticmethod
    def format_response(response: str, format_type: str = 'plain') -> str:
        """Format response for display"""
        if format_type == 'markdown':
            return response
        elif format_type == 'html':
            # Convert newlines to <br>
            return response.replace('\n', '<br>')
        else:
            return response
