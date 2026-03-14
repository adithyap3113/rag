from fastapi import FastAPI
from routers.upload_router import router as upload_router
from routers.query_router import router as query

app = FastAPI(title="Document Chat")

app.include_router(upload_router)
app.include_router(query)
