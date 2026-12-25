import reflex as rx

from .components.navbar import navbar
from .components.sidebar import mobile_sidebar, desktop_sidebar

from .states.customer import CustomerState
from .pages.dashboard import dashboard
from .pages.tables import tables
from .pages.customers import customers
from .pages.customer_analytics import customer_summary
from .pages.login import login
from .pages.sign_up import signup


def layout(page: rx.Component) -> rx.Component:
    return rx.vstack(
            navbar(),
            rx.hstack(
                    rx.mobile_and_tablet(
                        mobile_sidebar(),
                    ),
                    rx.desktop_only(
                            desktop_sidebar(),
                    ),
                    rx.vstack(
                        page,
                        width="100%",
                        padding_left=rx.breakpoints(
                            initial="3rem",
                            md="0"
                        )
                ),
                width="100%",
            ),
        width="100%",
        align="start",
        spacing="0",
        background_color="#f1f1f1",
    )
# Initialize the app
FONT_URL = (
    "https://fonts.googleapis.com/css2?family=Inter:ital,opsz,wght@0,14..32,100..900;1,14..32,100..900&family=Plus+Jakarta+Sans:ital,wght@0,200..800;1,200..800&display=swap"
    "family=Plus+Jakarta+Sans:ital,wght@0,400;0,500;0,600;0,700;1,400;1,600&"
    "family=JetBrains+Mono:wght@400;500&display=swap"
)
style = {
    "font_family": "'Plus Jakarta Sans', sans-serif",
    "--default-font-family": "'Plus Jakarta Sans', sans-serif",
    "--heading-font-family": "'Plus Jakarta Sans', sans-serif",
    "--code-font-family": "'JetBrains Mono', monospace",

    # Override Radix Themes global text scale:
    "--font-size-1": "11px",
    "--font-size-2": "13px",  # Default small text / table cells (normally 14px)
    "--font-size-3": "15px",  # Default body text (normally 16px)
    "--font-size-4": "17px",
    "--font-size-5": "20px",
    "-webkit-font-smoothing": "antialiased",
    "-moz-osx-font-smoothing": "grayscale",
}

app = rx.App(
    theme=rx.theme(
        appearance="light", 
        accent_color="crimson",
        ),
        style=style,
        stylesheets=[FONT_URL],
)


app.add_page(layout(dashboard()), route="/", title="Sakila Rover | Home"),
app.add_page(login, route="/login", title="Login to Sakila Rover"),
app.add_page(signup, route="/signup", title="Create an Account"),
app.add_page(layout(tables()), route="/tables", title="Tables")
app.add_page(layout(customers()), route="/customers", title="Customers", on_load= CustomerState.load_customers)
app.add_page(layout(customer_summary()), route="/customer_analytics", title="Customer Analytics", on_load=CustomerState.load_top_five_countries )
