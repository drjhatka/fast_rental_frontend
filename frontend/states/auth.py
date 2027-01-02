import httpx
import reflex as rx
import os
from pydantic import BaseModel



api_url = os.getenv("BACKEND_API_BASE_URL") or "http://localhost:8080"

class UserProfile(BaseModel):
    id: int | None = None
    username: str = ""
    email: str = ""
    role: str = "USER"

_client = httpx.AsyncClient(base_url="http://127.0.0.1:8000", timeout=10.0)

class AuthState(rx.State):

    access_token: str = rx.LocalStorage("", name="access_token")

    current_user: UserProfile | None = None

    # feedback state for login/signup
    is_loading: bool = False
    error_message: str = ""
    

    @rx.var
    def user_initial(self) -> str:
        name = (self.current_user.username if self.current_user else "").strip()
        return name[:1].upper() or "?"

    @rx.var
    def is_authenticated(self) -> bool:
        return bool(self.access_token) and self.current_user is not None

    @rx.var
    def auth_headers(self) -> dict[str, str]:
        if not self.access_token:
            return {}
        return {"Authorization": f"Bearer {self.access_token}"}

        # --- Event handlers ---

    @rx.event
    async def login(self, form_data: dict):  
            try:
                
                    response = await _client.post("/auth/token", data=form_data)
                    if response.status_code != 200:
                        try:
                            detail = response.json().get("detail", "Invalid credentials.")
                        except ValueError:
                            detail = "Invalid credentials."
                        self.error_message = detail
                        return 

                    data = response.json()                    
                    
                    #store access token in local storage
                    
                    self.access_token = data["access_token"]
                    print(f"Access token stored: {self.access_token}")
                    # # Fetch profile immediately if login doesn't return user info
                    
                    await self.fetch_current_user()
                    print(f"Current user after login: {self.current_user}")
                    return rx.redirect("/")
            except httpx.RequestError:
                self.error_message = "Network error. Please try again."
            finally:
                self.is_loading = False

    
    async def fetch_current_user(self):
        """Call on app/page load to hydrate current_user from a saved token."""
        if not self.access_token:
            self.current_user = None
            return

        try:
                resp = await _client.get("/auth/me", headers=self.auth_headers)
                #resp = await _client.get("/auth/me")
                #print(f"Fetch current user response: {resp.status_code}, {resp.text}")
                if resp.status_code == 200:
                    self.current_user = UserProfile(**resp.json())
                    
                    print(f"Fetched current user: {self.current_user}")
                else:
                    # Token expired or invalid -> clear session
                    self.logout()
        except httpx.RequestError:
            pass

    @rx.event
    def logout(self):
        self.access_token = ""
        self.current_user = None
        self.error_message = ""
        yield rx.redirect("/login")


def require_auth(self) -> rx.event.EventSpec | None:
        """Attach to protected pages' on_load to redirect unauthenticated users."""
        if not self.is_authenticated:
            return rx.redirect("/login")
        return None
    
    
async def profile(self):
        """Fetch the current user's profile from the backend."""
        if not self.access_token:
            self.current_user = None
            return

        try:
            async with httpx.AsyncClient(base_url=api_url, timeout=10.0) as client:
                resp = await client.get("/auth/me", headers=self.auth_headers())
                if resp.status_code == 200:
                    self.current_user = UserProfile(**resp.json())
                else:
                    # Token expired or invalid -> clear session
                    await self.logout()
        except httpx.RequestError:
            pass