from pydantic import BaseModel


class TokenRequest(BaseModel):
    mobile_no: str
    otp: str


class RefreshRequest(BaseModel):
    refresh_token: str


class QuizRequest(BaseModel):
    quiz_id: list[str]
