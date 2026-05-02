from pydantic import BaseModel, Field

class RawUserRequest(BaseModel):
    # The raw text from the user
    user_input: str = Field(..., min_length=3, max_length=500)
    # The context (e.g., "coding", "general", "summary")
    intent_context: str = Field(default="general")

class GatewayResponse(BaseModel):
    status: str
    optimized_prompt: str
    mock_ai_response: str