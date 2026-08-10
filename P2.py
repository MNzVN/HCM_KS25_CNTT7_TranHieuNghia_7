from pydantic import BaseModel, Field

class PlayerCreate(BaseModel):
    player_code: str = Field(min_length=4, max_length=10)
    rating: float = Field(gt=0)
    team_id: int

class playerTypeResponse(BaseModel):
    id: int
    name: str

    class config:
        from_attributes = True

class PlayerResponse(BaseModel):
    id: int
    player_code: str
    rating: float
    team: playerTypeResponse

class APIResponse(BaseModel):
    statusCode: int
    error: str| None
    message: str
    data: object| None