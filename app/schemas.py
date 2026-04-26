from pydantic import BaseModel

class HouseFeatures(BaseModel):
    property_type: str
    district: str
    city: str
    area_type: str
    parking_available: str
    garden_or_yard: str
    land_size_perch: float
    house_size_sqm: float
    bedrooms: int
    bathrooms: int
    floors: int
    age_years: int

class PredictionResponse(BaseModel):
    predicted_price_LKR: float