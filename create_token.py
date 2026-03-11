import os
from jose import jwt

SECRET_KEY = os.getenv("SECRET_KEY", "mysecretkey")
ALGORITHM = "HS256"

token = jwt.encode({"user": "client"}, SECRET_KEY, algorithm=ALGORITHM)
print(token)