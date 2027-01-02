import reflex as rx
from frontend.components.kpi_card import kpi_card
from frontend.states.auth import AuthState
def dashboard() -> rx.Component:
    return rx.cond(
        AuthState.is_authenticated,
        rx.text("Welcome to the Dashboard!", weight="bold"),
        rx.text("Please log in to access the dashboard.", weight="bold")
    )
    # return rx.grid(
            #     kpi_card("Total Customers","13,500",
            #                 "4%",False,"users-round",
            #                 "accent","VS Last 3 Months"),

            #     kpi_card("Total Films", "19,000",
            #     "5%", True, "film",
            #     "accent", "Added Last 3 Months"),

            #     kpi_card("Total Rentals", "119,000",
            #     "5%", True, "film",
            #     "accent", "Added Last 3 Months"),
            #     kpi_card("Total Rentals", "119,000",
            #         "5%", True, "film",
            #         "accent", "Added Last 3 Months"),
            #     kpi_card("Total Rentals", "119,000",
            #         "5%", True, "film",
            #         "accent", "Added Last 3 Months"),
            #     kpi_card("Total Rentals", "119,000",
            #         "5%", True, "film",
            #         "accent", "Added Last 3 Months"),
                
            #     rx.image(
            #         src=f"http://localhost:8000/users/view-image/1",
            #         alt="Staff picture",
            #         #width="150px",
            #     ),
            #     padding_top="2em",

            #     grid_template_columns=[
            #         "1fr",
            #         "1fr",
            #         "repeat(2,1fr)",
            #         "repeat(3,1fr)",
            #         "repeat(4,1fr)",
            #     ],
            #     gap="1rem",
            #     width="100%",
            # )