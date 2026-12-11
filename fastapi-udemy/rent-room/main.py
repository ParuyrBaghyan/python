from fastapi import FastAPI, status,HTTPException
from fastapi.staticfiles import StaticFiles

app = FastAPI(
    title="Rent a Room API",
    description="Book a stay in a house or room",
    version="1.0.0",
    contact={"name": "Pro", "email": "test@gmail.com"},
)

app.mount("/assets/",StaticFiles(directory="assets"), name="assets")

apartment = {
    "id": 1,
    "name": "Sunny 2-bedroom apartment",
    "price_per_night": 100,
    "bedrooms": 2,
    "bathrooms": 1,
}
house = {
    "id": 2,
    "name": "Sunny 2-bedroom apartment",
    "price_per_night": 200,
    "bedrooms": 2,
    "bathrooms": 3,
}
studio = {
    "id": 3,
    "name": "Sunny 1-bedroom studio",
    "price_per_night": 300,
    "bedrooms": 2,
    "bathrooms": 1,
}


@app.get("/", status_code=status.HTTP_200_OK)
def root():
    return {"message": "Welcom to rent rooms"}


@app.get("/rooms", status_code=status.HTTP_200_OK)
def get_rooms():
    return [apartment, house, studio]

@app.get("/rooms/faq", status_code=status.HTTP_200_OK)
def get_room_faq():
    return{
        "check_in":"From 3PM",
        "check_out":"Until 11AM"
    }

@app.get("/rooms/{room_id}", status_code=status.HTTP_200_OK)
def get_room(room_id: int):
    for room in [apartment, house, studio]:
        if room["id"] == room_id:
            return room
    
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Room not found")