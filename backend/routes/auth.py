# backend/routes/auth.py
from fastapi import Request, HTTPException, status
import requests
import os

# Make sure NEXTAUTH_URL points to your frontend
NEXTAUTH_URL = os.environ.get("NEXTAUTH_URL", "http://sso-frontend:3000")

def get_current_user(request: Request):
    """
    Validate the NextAuth session by calling the frontend session API.
    Returns the logged-in user's info (name, email, etc.).
    """
    # Try both cookie names NextAuth may use
    session_token = request.cookies.get("next-auth.session-token")
    if not session_token:
        session_token = request.cookies.get("__Secure-next-auth.session-token")

    if not session_token:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Unauthorized")

    # Call NextAuth session API
    try:
        cookies = {
            "next-auth.session-token": session_token,
            "__Secure-next-auth.session-token": session_token,
        }
        response = requests.get(f"{NEXTAUTH_URL}/api/auth/session", cookies=cookies)
        data = response.json()
        if not data or "user" not in data:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid session")
        return data["user"]  # returns dict with email, name, image, etc.
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=f"Invalid session: {e}")
