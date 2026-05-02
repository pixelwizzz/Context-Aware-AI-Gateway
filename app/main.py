from fastapi import FastAPI, HTTPException
from app.schemas import RawUserRequest, GatewayResponse
from app.intelligence import process_through_gateway

app = FastAPI(
    title="Context-Aware AI Gateway",
    description="Middleware for prompt optimization and AI routing",
    version="1.0.0"
)


@app.get("/health")
def health_check():
    return {"status": "Gateway is operational"}


@app.post("/v1/chat", response_model=GatewayResponse)
def ai_chat_gateway(request: RawUserRequest):
    try:
        # Pass the validated data into our pipeline
        result = process_through_gateway(
            user_input=request.user_input,
            intent=request.intent_context
        )

        return GatewayResponse(
            status="success",
            optimized_prompt=result["optimized_prompt"],
            mock_ai_response=result["mock_ai_response"]
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))