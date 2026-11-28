from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app import seed
from app.modules.tip_04_ns_peer_visibility import api as tip04_api
from app.routers import api

app = FastAPI(title="载界", version="0.1.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])


@app.on_event("startup")
def _启动():
    seed.初始化库()


app.include_router(api)
# 04 刀口（跨名空间窥视）独立前缀，与底座路由互不覆盖。
app.include_router(tip04_api, prefix="/04")
