


from fastapi import FastAPI

from app.routes.customers import router as customer_router
from app.routes.recipients import router as recipient_router
from app.routes.transfers import router as transfer_router


app = FastAPI(
    title="Wiremit Transfer Service",
    description="A simple money transfer API",
    version="1.0.0"
)


# Register API routes
app.include_router(customer_router)
app.include_router(recipient_router)
app.include_router(transfer_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to Wiremit Transfer Service API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}
