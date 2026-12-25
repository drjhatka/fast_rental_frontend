import reflex as rx
from frontend.states import customer
from frontend.states.customer import CustomerState


def render_customer_row(customer: customer.CustomerDict) -> rx.Component:
    return rx.table.row(
        rx.table.cell(customer["customer_id"]),
        rx.table.cell(customer["full_name"]),
        rx.table.cell(
            rx.cond(customer["address"].bool() | customer["city"].bool() | customer["country"].bool() , 
                    f"{customer['address']}, {customer['city']}, {customer['country']}", "N/A"),
            font_size="12px"
        ),
        rx.table.cell(rx.cond(customer["active"], rx.icon("check", size=40, color="green"), rx.icon("x", size=6, color="red"))),
        rx.table.cell(
            rx.link(
              rx.button("View Details", size="2", color_scheme="blue"),
              href=f"/customers/{customer['customer_id']}",
            )
        ),
        rx.table.cell(
            rx.badge(
                {f" {customer['current_rentals'].to_string()}"},
                variant="surface", size="3", font_size="18px", font_weight="bold",
                color_scheme=rx.cond(customer["has_overdue"], "red", "green"),
            )        
        )
    )

# create customer table page, load customers from API, and display in a table with pagination
def customers():
    # spinner while loading
    return rx.cond(CustomerState.loading,
        rx.vstack(
            rx.spinner(size="3", color=rx.color("accent", 9)),
            rx.text("Loading customers...", font_size="lg", color=rx.color("gray", 7)),
            align="center",
            justify="center",
            height="100%",
            color=rx.color("cyan")

        ), 
        rx.vstack(
            rx.heading("Customers", size="2", margin_bottom="1em"),
            rx.box(
                rx.table.root(
                    rx.table.header (
                        rx.table.row(
                        rx.table.cell("ID"),
                        rx.table.cell("Name"),                       
                        rx.table.cell("Address"),
                        rx.table.cell("Active"),
                        rx.table.cell("Details"),
                        rx.table.cell("Current Rentals"),  # Empty cell for spacing
                        font_weight="bold",
                        bg=rx.color("gray", 4),
                        
                    )

                ),
                rx.table.body(
                    rx.foreach(CustomerState.customers, render_customer_row)
                ),
                width="100%",
                border="1px solid",
                border_color=rx.color("gray", 4),
                border_radius="md",
            ),
            #overflow_x="auto",
            width="100%",
        ),
        # Pagination controls
        rx.hstack(
            # Previous button
            rx.button(
                "Previous",
                on_click=lambda: CustomerState.set_page(CustomerState.page - 1),
                disabled=CustomerState.page <= 1,
            ),
            # Page info
            rx.text(f"Page {CustomerState.page} of {CustomerState.total_pages}"),
            # Next button
            rx.button(
                "Next",
                on_click=lambda: CustomerState.set_page(CustomerState.page + 1),
                disabled=CustomerState.page >= CustomerState.total_pages,
            ),
            spacing="1",
            margin_top="1em",
        ),
        width="100%",
        padding="1em",
        )

    )