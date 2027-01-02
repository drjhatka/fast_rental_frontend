import httpx
import reflex as rx
from enum import StrEnum
from typing import TypedDict
import pycountry
from frontend.states.async_client_singleton import get_client

API_BASE = "http://127.0.0.1:8000"

async def create_customer(self, customer_data: dict)->tuple[RegisterResult, dict | None]:
        """Create a new customer."""
        try:
            client = await get_client()
            response = await client.post(
                f"{API_BASE}/users/register",
                json=customer_data
            )
            response.raise_for_status()
            print(f"Customer created successfully: {response.json()}")
            # Reload customers after creation
            return (RegisterResult.OK, response.json())
        except httpx.HTTPStatusError as exc:
            self.error = f"API error {exc.response.status_code}: {exc.response.text}"
        except httpx.RequestError as exc:
            self.error = f"Could not reach API: {exc}"

class RegisterResult(StrEnum):
    OK = "OK"
    EMAIL_ALREADY_EXISTS = "EMAIL_ALREADY_EXISTS"
    INVALID_DATA = "INVALID_DATA"
    UNKNOWN_ERROR = "UNKNOWN_ERROR"

def get_flag_url(country_name: str, width: int = 20) -> str:
    cleaned = country_name.strip()
    if not cleaned:
        return ""
    try:
        country = pycountry.countries.search_fuzzy(cleaned)[0]
        alpha_2 = getattr(country, "alpha_2", None)
        if not alpha_2:
            return ""
        return f"https://flagcdn.com/w{width}/{alpha_2.lower()}.png"
    except LookupError:
        return ""

class CountryRow(TypedDict):
    COUNTRY: str
    COUNT: int
    FLAG: str

class AddressDict(TypedDict):
    address_id: int
    address: str
    address2: str | None
    district: str
    postal_code: str | None
    phone: str
    city: str
    
class TopFiveCountries(TypedDict):
    country:str
    count:int

class CustomerDict(TypedDict):
    customer_id: int
    full_name: str
    first_name: str
    last_name: str
    email: str | None
    active: bool
    create_date: str          # ISO string, not datetime
    phone: str | None
    postal_code: str | None
    address: AddressDict  # Can be a string or an AddressDict
    city: str | None
    country: str | None
    current_rentals: int  # New field for current rentals
    has_overdue: bool  # New field for overdue rentals

class CustomerState(rx.State):
    customers: list[CustomerDict] = []
    top_five_countries : list[CountryRow] =[]
    loading: bool = False
    error: str = ""

    page: int = 1
    page_size: int = 20  # number of rows per page
    total_pages: int = 0
    total_rows: int = 0

    

    @rx.event
    def set_page(self, new_page: int):
        """Set the current page and reload customers."""
        if 1 <= new_page <= self.total_pages:
            self.page = new_page
            return CustomerState.load_customers  # Reload customers for the new page

    @rx.event
    async def load_customers(self):
        self.loading = True
        self.error = ""
        yield  # push the loading state to the browser immediately

        try:
            client = await get_client()
            response = await client.get(
                "/customers",
                params={"page": self.page, "page_size": self.page_size},
            )
            response.raise_for_status()
            data = response.json()
            # print("Loaded customers:", data)  # Debugging log
            self.customers = data["rows"]
            self.total_pages = data["total_pages"]
            self.total_rows = data["total_rows"]
        except httpx.HTTPStatusError as exc:
            self.error = f"API error {exc.response.status_code}: {exc.response.text}"
        except httpx.RequestError as exc:
            self.error = f"Could not reach API: {exc}"
        finally:
            self.loading = False

    @rx.event
    async def load_top_five_countries(self):
        try:
            client = await get_client()
            response = await client.get(
                "/customers/top-five-countries"
            )
            data = response.json()
            self.top_five_countries = [
                {
                    "COUNTRY": row["COUNTRY"],
                    "COUNT": int(row["COUNT"]),
                    "FLAG": get_flag_url(row["COUNTRY"]),
                }
                for row in data
            ]
        except httpx.RequestError as err:
            print(err)


