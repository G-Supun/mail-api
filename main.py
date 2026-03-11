import os
from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import jwt, JWTError
from pydantic import BaseModel
from gmail_tool import move_to_promotions

app = FastAPI()

# JWT configuration
SECRET_KEY = os.getenv("SECRET_KEY", "mysecretkey")
ALGORITHM = "HS256"

security = HTTPBearer()

# ---------- Data Model ----------
class Message(BaseModel):
    message_id: str
    subject: str
    body: str


# ---------- JWT Verification ----------
def verify_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")


# ---------- Promotional Detector ----------
PROMO_KEYWORDS = [
    "discount",
    "offer",
    "sale",
    "buy now",
    "limited time",
    "deal",
    "promotion",
    "free",
]

def detect_promotional_email(subject: str, body: str):
    text = (subject + " " + body).lower()

    for keyword in PROMO_KEYWORDS:
        if keyword in text:
            return True

    return False


# ---------- Home ----------
@app.get("/")
def home():
    return {"message": "REST API running"}


# ---------- Main Endpoint ----------
@app.post("/identify-message")
def identify_message(data: Message, user=Depends(verify_token)):

    # Analyze message
    is_promotional = detect_promotional_email(data.subject, data.body)

    # Decision
    message_type = "promotional" if is_promotional else "normal"

    # Plan action
    if is_promotional:
        planned_action = "move_to_promotions"
        action_result = move_to_promotions(data.message_id)
    else:
        planned_action = "keep_in_inbox"
        action_result = {"status": "No action executed"}

    return {
        "status": "Message processed",
        "message_id": data.message_id,
        "message_type": message_type,
        "planned_action": planned_action,
        "action_result": action_result
    }