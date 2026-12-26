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
from .styles.style_dictionary import global_style
from .layout import base_layout

FONT_URL="https://fonts.googleapis.com/css2?family=Inter:ital,opsz,wght@0,14..32,100..900;1,14..32,100..900&family=Plus+Jakarta+Sans:ital,wght@0,200..800;1,200..800&display=swap"

# Initialize the app
app = rx.App(
    theme=rx.theme(
        appearance="light", 
        accent_color="teal"),
        style=global_style,
        stylesheets=[FONT_URL],
)


app.add_page(base_layout(dashboard()), route="/", title="Sakila Rover | Home"),
app.add_page(base_layout(tables()), route="/tables", title="Tables")
app.add_page(base_layout(customers()), route="/customers", title="Customers", on_load= CustomerState.load_customers)
app.add_page(base_layout(customer_summary()), route="/customer_analytics", title="Customer Analytics", on_load=CustomerState.load_top_five_countries )

app.add_page(login, route="/login", title="Login to Sakila Rover"),
app.add_page(signup, route="/signup", title="Create an Account"),