import reflex as rx
from frontend.states.state import AppState


def nav_link(label: str, href: str, icon: str):
    """A single navigation link that highlights when active."""
    is_active = rx.State.router.url.path == href
    return rx.link(
        rx.hstack(
            rx.icon(icon, size=10),
            rx.text(label, size="1", font_weight="500"),
            align="center",
            width="100%",
        ),
        box_shadow="0px 1px gray",
        href=href,
        width="100%",
        border_radius="4px",
        padding="0.3em 2em",
        color=rx.cond(is_active, rx.color("red", 9), rx.color("blue", 11)),
        # box_shadow="0 10px 0px rgba(0, 1, 0, 0.15)",
        bg=rx.cond(is_active, rx.color("slate", 3), rx.color("sand", 1)),
        _hover={
            "bg": rx.cond(is_active, rx.color("gray", 5), rx.color("bronze", 1)),
            "text_decoration": "none",
            "box_shadow": "0 6px 6px rgba(0, 1, 0, 0.15)",
            "border_bottom": f"1px solid {rx.color('accent', 2)}",
        },
        border_bottom=f"1px solid {rx.color('accent', 5)}",
        on_click = AppState.close_sidebar.close,  # Close mobile menu on click
    )


def sidebar_content():
    """The actual contents of the sidebar."""
    return rx.vstack(
        rx.hstack(
            rx.image(
            src="/logo.webp",
            width="30px",
            height="30px",
            alt="Sakila DB Rover Logo",
            ),
            rx.heading("Sakila DB Rover", size="3"),
            align="center",
            justify="center",
            width="100%",
            padding_top="1em",
            color="#500929C3",
        ),
        rx.separator(),
        rx.vstack(
                nav_link("Dashboard", "/", "layout-dashboard"),
                nav_link("Tables", "/tables", "table"),
                nav_link("Customers", "/customers", "users"),
                nav_link("Customer Analytics", "/customer_analytics", "trending-up"),
            #    background_color=rx.color("gray", 11),
               spacing="2"
        ),
        background_color="#CAE0DDF1",
        width="100%",
        height="100%",
        spacing="2",
        padding="1em",
    )


def mobile_sidebar():
    """Wraps the sidebar in a Drawer for mobile screens."""
    return rx.drawer.root(
        rx.drawer.trigger(
            rx.button(rx.icon("menu"), on_mouse_enter=AppState.set_sidebar_open(True), variant="ghost", size="3",
                      cursor="pointer")
        ),
        rx.drawer.overlay(),
        rx.drawer.portal(
            rx.drawer.content(
                rx.box(
                    sidebar_content(),
                    height="100%",
                    width="100%",

                ),
                width="200px",
                height="100%",
                bg=rx.color("gray", 1),

            )
        ),
        open=AppState.sidebar_open,
        on_open_change=AppState.set_sidebar_open,
        direction="left"
    )
