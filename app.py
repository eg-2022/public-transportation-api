from fastapi import FastAPI, HTTPException, status
import json

app = FastAPI()

#API routes

@app.get("/")
async def root() -> object:
    """Root path, this is the beginning point of the whole API."""
    return {"message": "Public API for public system transportation."}

@app.get("/routes")
async def get_routes():
    """Get all routes"""
    with open('dataset.json', 'r', encoding='utf-8') as file:
        routes = json.load(file)

    return routes

@app.get("/route")
async def route_not_declared():
    """This will raise an HTTPException in case where the user doesn't declare a route ID."""
    raise HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail="Please provide a route_id. Example: /route/1"
    )

@app.get("/route/{route_id}")
async def get_route_by_id(route_id: str):
    """Get one route specified by an ID"""
    with open('dataset.json', 'r', encoding='utf-8') as file:
        routes = json.load(file)
    
    for route in routes:
        if route.get('route_id') == route_id:
            return route
    
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Item not found"
    )