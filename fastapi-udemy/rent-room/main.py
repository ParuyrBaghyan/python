from fastapi import FastAPI, status

app = FastAPI(
    title="Rent a Room API",
    description="Book a stay in a house or room",
    version="1.0.0",
    contact={"name": "Pro", "email": "test@gmail.com"},
)


@app.get("/", status_code=status.HTTP_200_OK)
def root():
    return {"message": "Welcom to rent rooms"}
