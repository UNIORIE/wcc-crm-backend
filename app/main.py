from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.auth.router import router as auth_router
from app.users.router import router as users_router

app = FastAPI(
    title="WCC CRM Backend",
    description="CRM system for Weekend Chicken Club",
    version="0.1.0"
)

# CORS 設定（開發用，production 要改成你前端的 domain）
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 正式環境改成 ["https://your-frontend.com"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 註冊路由
app.include_router(auth_router, prefix="/auth", tags=["auth"])
app.include_router(users_router, prefix="/users", tags=["users"])

@app.get("/health")
def read_health():
    return {"status": "ok"}