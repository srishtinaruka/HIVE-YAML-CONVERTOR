from __future__ import annotations

import os
from typing import Optional, List, Dict, Any
from dotenv import load_dotenv
import litellm

from agents import Agent, Runner, function_tool
from agents.extensions.models.litellm_model import LitellmModel
from utils.prompts.DocumentAnalyst import DocumentAnalyst_instructions

load_dotenv()

# Configure litellm to use Gemini API (not Vertex AI)
# This prevents litellm from trying to use Vertex AI credentials
litellm.drop_params = True  # Drop unknown parameters

class DocumentAgent:
    def __init__(self):
        """
        Initialize the Document Agent with Gemini model via LiteLLM.
        Uses environment variables for API key and model configuration.
        """
        self.api_key = os.getenv("GEMINI_API_KEY")
        # Use "gemini/" prefix to explicitly route to Gemini API (not Vertex AI)
        default_model = "gemini/gemini-1.5-flash"
        self.model = os.getenv("GEMINI_MODEL", default_model)
        # Ensure model name has "gemini/" prefix for regular API
        if not self.model.startswith("gemini/"):
            self.model = f"gemini/{self.model}"
        
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY environment variable is required")
        
        # Set environment variable to use Gemini API key (not Vertex AI)
        # This prevents litellm from trying to use Vertex AI credentials
        os.environ["GEMINI_API_KEY"] = self.api_key
        
        # Clear any Vertex AI related environment variables that might cause conflicts
        # These would trigger Vertex AI mode instead of regular Gemini API
        vertex_env_vars = [
            "GOOGLE_APPLICATION_CREDENTIALS",
            "GOOGLE_CLOUD_PROJECT",
            "GCLOUD_PROJECT",
            "VERTEX_PROJECT",
            "VERTEX_LOCATION"
        ]
        
        # Temporarily unset Vertex AI vars if they exist (save original values)
        saved_vertex_vars = {}
        for var in vertex_env_vars:
            if var in os.environ:
                saved_vertex_vars[var] = os.environ.pop(var)
        
        try:
            self.agent = Agent(
                name="DocumentAnalyst",
                instructions=DocumentAnalyst_instructions,
                model=LitellmModel(model=self.model, api_key=self.api_key),
                tools=[],
            )
        finally:
            # Restore original Vertex AI vars if they were set (for other parts of the app)
            for var, value in saved_vertex_vars.items():
                os.environ[var] = value
    
    async def query_documents(
        self, 
        user_query: str, 
        documents: Optional[List[str]] = None,
        chat_history: Optional[List[Dict[str, Any]]] = None
    ) -> str:
        """
        Process a user query by analyzing provided documents and maintaining chat context.
        
        Args:
            user_query: The user's question
            documents: Optional list of documents to analyze
            chat_history: Optional list of previous messages in the conversation
            
        Returns:
            The agent's response
        """
        if documents is None:
            documents = []
        
        if chat_history is None:
            chat_history = []
        
        # Build context from chat history
        context_parts = []
        
        # Add chat history context if available
        if chat_history:
            context_parts.append("=== CONVERSATION HISTORY ===")
            context_parts.append("Use this conversation history to understand context and previous requests.")
            context_parts.append("If the user asks to modify YAML, refer to the YAML in the conversation history.")
            context_parts.append("If the user previously provided a HIVE query, use it from history instead of asking again.\n")
            
            for msg in chat_history[-10:]:  # Include last 10 messages for context
                role = msg.get('role', 'user')
                content = msg.get('content', '')
                if role == 'user':
                    context_parts.append(f"User: {content}")
                elif role == 'assistant':
                    # Truncate very long assistant responses in history
                    content_preview = content[:500] + "..." if len(content) > 500 else content
                    context_parts.append(f"Assistant: {content_preview}")
            context_parts.append("\n=== END HISTORY ===\n")
        
        # Prepare the query with context
        context_str = "\n".join(context_parts) if context_parts else ""
        query_with_context = f"{context_str}Current Query: {user_query}\nDocuments available: {len(documents)} documents"
        
        result = await Runner.run(self.agent, query_with_context)
        return result.final_output


async def create_document_agent() -> DocumentAgent:
    """
    Factory function to create a DocumentAgent instance.
    
    Returns:
        Configured DocumentAgent instance
    """
    return DocumentAgent()