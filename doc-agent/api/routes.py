from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional, List
from utils.ai.agent import create_document_agent

router = APIRouter()

class ChatMessage(BaseModel):
    role: str  # 'user' or 'assistant'
    content: str

class QueryRequest(BaseModel):
    query: str
    current_timestamp: str
    email: str
    chat_history: Optional[List[ChatMessage]] = []

class QueryResponse(BaseModel):
    message: str
    status: str
    status_code: int

@router.post("/query", response_model=QueryResponse)
async def process_query(request: QueryRequest):
    """
    Process a query from the frontend with user information.
    
    Args:
        request: QueryRequest containing query, current_timestamp, and email
        
    Returns:
        QueryResponse with message, status, and status_code
    """
    try:
        # Create document agent
        agent = await create_document_agent()
        
        # Convert Pydantic models to dicts for chat history
        chat_history = [
            {"role": msg.role, "content": msg.content}
            for msg in request.chat_history
        ] if request.chat_history else []
        
        # Process the query using the agent with chat history
        agent_response = await agent.query_documents(
            request.query, 
            chat_history=chat_history
        )
        
        return QueryResponse(
            message=agent_response,
            status="success",
            status_code=200
        )
    except Exception as e:
        return QueryResponse(
            message=f"Error processing query: {str(e)}",
            status="error",
            status_code=500
        )