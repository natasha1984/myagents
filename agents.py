"""
Agent interface for integrating multiple AI providers
"""
import os
import requests
from abc import ABC, abstractmethod
from typing import List, Dict


class Agent(ABC):
    """Base class for AI agents"""
    
    def __init__(self, name: str):
        self.name = name
    
    @abstractmethod
    def chat(self, message: str, conversation_history: List[Dict] = None) -> str:
        """Send a message and get a response"""
        pass


class OpenAIAgent(Agent):
    """Agent using OpenAI API (compatible with GitHub Models API)"""
    
    def __init__(self, name: str = "OpenAI", api_key: str = None, model: str = "gpt-4"):
        super().__init__(name)
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        self.model = model
        self.base_url = "https://api.openai.com/v1"
    
    def chat(self, message: str, conversation_history: List[Dict] = None) -> str:
        """Send a message to OpenAI API"""
        if not self.api_key:
            return "Error: API key not configured"
        
        messages = conversation_history or []
        messages.append({"role": "user", "content": message})
        
        try:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            data = {
                "model": self.model,
                "messages": messages,
                "max_tokens": 1000
            }
            
            response = requests.post(
                f"{self.base_url}/chat/completions",
                headers=headers,
                json=data,
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                return result["choices"][0]["message"]["content"]
            else:
                return f"Error: {response.status_code} - {response.text}"
        except Exception as e:
            return f"Error: {str(e)}"


class GitHubModelsAgent(Agent):
    """Agent using GitHub Models API"""
    
    def __init__(self, name: str = "GitHub Copilot", github_token: str = None):
        super().__init__(name)
        self.github_token = github_token or os.getenv("GITHUB_TOKEN")
        self.base_url = "https://models.inference.ai.azure.com"
        self.model = "gpt-4o"
    
    def chat(self, message: str, conversation_history: List[Dict] = None) -> str:
        """Send a message to GitHub Models API"""
        if not self.github_token:
            return "Error: GitHub token not configured"
        
        messages = conversation_history or []
        messages.append({"role": "user", "content": message})
        
        try:
            headers = {
                "Authorization": f"Bearer {self.github_token}",
                "Content-Type": "application/json"
            }
            
            data = {
                "model": self.model,
                "messages": messages,
                "max_tokens": 1000
            }
            
            response = requests.post(
                f"{self.base_url}/chat/completions",
                headers=headers,
                json=data,
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                return result["choices"][0]["message"]["content"]
            else:
                return f"Error: {response.status_code} - {response.text}"
        except Exception as e:
            return f"Error: {str(e)}"


class AgentManager:
    """Manages multiple AI agents"""
    
    def __init__(self):
        self.agents = {}
        self.initialize_agents()
    
    def initialize_agents(self):
        """Initialize available agents"""
        # Try to initialize GitHub Models agent
        github_token = os.getenv("GITHUB_TOKEN")
        if github_token:
            self.agents["github"] = GitHubModelsAgent("GitHub Copilot", github_token)
        
        # Try to initialize OpenAI agent
        openai_key = os.getenv("OPENAI_API_KEY")
        if openai_key:
            self.agents["openai"] = OpenAIAgent("OpenAI GPT-4", openai_key)
    
    def get_agent(self, agent_id: str) -> Agent:
        """Get an agent by ID"""
        return self.agents.get(agent_id)
    
    def list_agents(self) -> List[Dict]:
        """List all available agents"""
        return [
            {"id": agent_id, "name": agent.name}
            for agent_id, agent in self.agents.items()
        ]
    
    def chat(self, agent_id: str, message: str, conversation_history: List[Dict] = None) -> str:
        """Send a message to a specific agent"""
        agent = self.get_agent(agent_id)
        if not agent:
            return f"Error: Agent '{agent_id}' not found"
        
        return agent.chat(message, conversation_history)
