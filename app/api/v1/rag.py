from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class QueryRequest(BaseModel):
    question: str

class QueryResponse(BaseModel):
    answer: str
    source: str

@router.post("/rag/query", response_model=QueryResponse)
async def rag_query(request: QueryRequest):
    # ⚠️ 注意：这里故意返回 Mock 数据，不要接真实 LLM
    return QueryResponse(
        answer=f"[Mock] 针对'{request.question}'的运维建议：请检查服务器内存使用率。",
        source="knowledge_base_v1"
    )