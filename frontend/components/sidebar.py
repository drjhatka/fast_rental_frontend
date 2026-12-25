import reflex as rx
from frontend.states.state import AppState
from frontend.components.navigation_menus import  sidenav_link


def mobile_sidebar_content():
    """The actual contents of the sidebar."""
    return rx.vstack(
        rx.vstack(
            sidenav_link("Dashboard", "/", "layout-dashboard"),
            sidenav_link("Tables", "/tables", "table"),
            sidenav_link("Customers", "/customer_analytics", "users"),
            sidenav_link("Inventory", "/inventory", "boxes"),
            sidenav_link("Films", "/films", "film"),
            sidenav_link("Rentals", "/rentals", "disc_3"),
            sidenav_link("Payments", "/payments", "credit-card"),
            rx.separator(),
            rx.hstack(rx.text("Project Summary", size="1",  color_scheme="teal"), padding_left="0.5em"),
            sidenav_link("Project Docs", "/customer_analytics", "notebook-text"),
            rx.separator(),
            rx.hstack(rx.text("Dev Profile", size="1", weight="regular", color_scheme="teal"), padding_left="0.5em"),
            sidenav_link("About Me", "/customer_analytics", "hat-glasses"),
            width="100%",
            overflow_y="auto"
        ),
        background_color=rx.color("slate", 2),
        width="100%",
        height="100vh",
        justify="center",
    )

def desktop_sidebar_content():
    """The actual contents of the sidebar."""
    return rx.hstack(
        rx.vstack(
                sidenav_link("Dashboard", "/", "layout-dashboard"),
                sidenav_link("Tables", "/tables", "table"),
                sidenav_link("Customers", "/customer_analytics", "users"),
                sidenav_link("Inventory", "/customers", "boxes"),
                sidenav_link("Films", "/films", "film"),
                sidenav_link("Rentals", "/rentals", "disc_3"),
                sidenav_link("Payments", "/payments", "credit-card"),
                rx.separator(),
                rx.hstack(rx.text("Project Summary", size="1", color_scheme="teal" ), padding_left="1em"),

                sidenav_link("Project Docs", "/customer_analytics", "notebook-text"),
                rx.separator(),

                rx.hstack(rx.text("Dev Profile", size="1", color_scheme="teal"), padding_left="1em"),
                sidenav_link("About Me", "/customer_analytics", "hat-glasses"),

            width="100%",
        ),
        background_color=rx.color("slate",2),
        box_shadow=f"0 2px 6px {rx.color('slate', 8)}",
        width="100%",
        height="100vh",
        spacing="1",
        padding_top="1em",
        margin_top="0.2em",
        justify="center",
    )

def desktop_sidebar():
    return rx.box(
        desktop_sidebar_content(),
        width="200px",
        height="100%",
        border_right=f"2px solid {rx.color('slate', 6)}",
        display=["none", "none", "block", "block", "block"], # Hide on mobile/tablet
        #position="sticky",
        #top="0",
    )

def mobile_sidebar():
    """Wraps the sidebar in a Drawer for mobile screens."""
    return rx.drawer.root(
        rx.drawer.trigger(
            rx.hstack(
                    rx.button(
                            rx.icon("chevrons-right", size=20, color=rx.color("blue", 12)),
                                  variant="ghost",
                                  padding="0px 0px 0px 0px",
                                  size="1",
                                  cursor="pointer",
                                  _hover={
                                      "background": rx.color("slate", 5),
                                  },
                                  #justify="center",
                                on_click=AppState.set_sidebar_open(False),

                            ),
                    box_shadow=f"0 4px 6px {rx.color('slate', 10)}",
                    width="40px",
                    height="100vh",
                    align="center",
                    justify="center",
                    position="fixed",
                    top="4",
        ), # end trigger component
        ),
        rx.drawer.overlay(display=rx.breakpoints(initial="block", md="none")),
        rx.drawer.portal(
            rx.drawer.content(
                rx.hstack(
                    rx.vstack(
                        rx.button(
                            rx.icon("chevrons-left",size=20,
                                    _hover={
                                        "color": "white"
                                        }
                                    ),
                            cursor="pointer",
                            variant="ghost",
                             _hover={
                                "background": rx.color("teal", 9),
                             },
                            on_click=AppState.close_sidebar
                        ), # end button
                        align="center",
                        justify="center",
                        height="100vh",
                        bg=rx.color("slate", 3),
                    ),# end vstack wrapper
                    mobile_sidebar_content(),
                    display=rx.breakpoints(initial="flex", lg="none"),
                ),
                width="180px",
                bg=rx.color("gray", 1),
                display=rx.breakpoints(initial="flex", md="none"),
                overflow_y="auto",
            ), #end drawer content
        ),# end portal
        height="100%",
        open=AppState.sidebar_open,
        on_open_change=AppState.set_sidebar_open,
        direction="left",
        #position="fixed",
    )
