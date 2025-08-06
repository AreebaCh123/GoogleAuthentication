from django.shortcuts import render, redirect
import urllib.parse
import requests

GOOGLE_CLIENT_ID = ''
GOOGLE_CLIENT_SECRET ='' 
REDIRECT_URI = "http://localhost:8000/oauth/callback"

def home(request):
    return render(request, "main/home.html")

def google_login(request):
    base_url = "https://accounts.google.com/o/oauth2/v2/auth"
    params = {
        "client_id": GOOGLE_CLIENT_ID,
        "redirect_uri": REDIRECT_URI,
        "response_type": "code",
        "scope": "openid email profile",
        "access_type": "offline",
        "prompt": "consent"
    }
    url = f"{base_url}?{urllib.parse.urlencode(params)}"
    return redirect(url)

def google_callback(request):
    code = request.GET.get("code")

    # Exchange code for tokens
    token_url = "https://oauth2.googleapis.com/token"
    data = {
        "code": code,
        "client_id": GOOGLE_CLIENT_ID,
        "client_secret": GOOGLE_CLIENT_SECRET,
        "redirect_uri": REDIRECT_URI,
        "grant_type": "authorization_code"
    }
    r = requests.post(token_url, data=data)
    tokens = r.json()

    access_token = tokens.get("access_token")

    # Get user info
    userinfo_url = "https://www.googleapis.com/oauth2/v3/userinfo"
    userinfo_response = requests.get(
        userinfo_url,
        headers={"Authorization": f"Bearer {access_token}"}
    )
    user_info = userinfo_response.json()

    return render(request, "main/welcome.html", {
        "name": user_info["name"]
    })
