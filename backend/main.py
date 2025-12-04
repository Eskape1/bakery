from fastapi import FastAPI
from db.database import engine, Base
from routers import router_orders, router_clients, router_cakes

from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title='Bakery', version='1', description='Bakery mvp')

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:63342"],
    allow_credentials=True,
    allow_methods=["*"],
)

#making database if it not exist yet
#Base.metadata.drop_all(engine)

Base.metadata.create_all(bind=engine)

#our routers
app.include_router(router_clients)
app.include_router(router_orders)
app.include_router(router_cakes)


@app.get("/")
def hello():
    return {"hello": "world"}

#temporarily
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app="main:app", port=5000, reload=True)

