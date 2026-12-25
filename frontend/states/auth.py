import httpx
import reflex as rx
import os
from pydantic import BaseModel
from frontend.states.async_client_singleton import _client

api_url = os.getenv("BACKEND_API_BASE_URL") or "http://localhost:8080"


class UserProfile(BaseModel):
    id: int | None = None
    username: str = ""
    email: str = ""
    role: str = "USER"


class AuthState(rx.State):
    default_current_user : dict|None = None

    access_token: str = rx.LocalStorage("", name="access_token")

    current_user: UserProfile | None = None

    # feedback state for login/signup
    is_loading: bool = False
    error_message: str = ""


    @rx.var
    def user_initial(self) -> str:
        user = self.default_current_user or {}
        name = (user.get("username") or "").strip()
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
    async def login(self, form_data: dict):
            self.is_loading = True
            self.error_message = ""


            try:
                async with _client:

                    response = await _client.post("/auth/token", data=form_data)

                    if response.status_code != 200:
                        try:
                            detail = response.json().get("detail", "Invalid credentials.")
                        except ValueError:
                            detail = "Invalid credentials."
                        self.error_message = detail
                        return "Invalid credentials."

                    data = response.json()
                    print(data["access_token"])
                    self.access_token = data["access_token"]

                    # # Fetch profile immediately if login doesn't return user info
                    # if "user" in data:
                    #     self.current_user = UserProfile(**data["user"])
                    # else:
                    #     await self.fetch_current_user()
                    #
                    return rx.redirect("/")
            except httpx.RequestError:
                self.error_message = "Could not reach backend server."
            finally:
                self.is_loading = False

    async def fetch_current_user(self):
        """Call on app/page load to hydrate current_user from a saved token."""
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

    def logout(self):
        self.access_token = ""
        self.current_user = None
        self.error_message = ""
        return rx.redirect("/login")


    def require_auth(self) -> rx.event.EventSpec | None:
        """Attach to protected pages' on_load to redirect unauthenticated users."""
        if not self.is_authenticated:
            return rx.redirect("/login")
        return None