import reflex as rx
from frontend.states.state import AppState

def navbar_link(text: str, url: str) -> rx.Component:
    return rx.link(
                text,
                    size="2",
                    weight="medium",
                    color=rx.color("crimson",shade=11),
                    href=url,
                    underline="none",
                    background_color="transparent",
                    transition="all 0.2s ease",
                    text_decoration="none",
                    _hover={
                        "opacity": "1",
                        "color": rx.color("slate", 1),
                        "background_color": rx.color("tomato", 10),
                        "text_decoration": "none",
                    },

            padding="0.5em",
            width="12em",
            justify="center",
            text_align="center",
            border_bottom = f"1px solid {rx.color('jade', 11)}"
    )

def sidenav_link(label: str, href: str, icon: str):
    """A single navigation link that highlights when active."""
    is_active = rx.State.router.url.path == href

    return rx.link(
        rx.hstack(
            rx.icon(icon, size=18),
            rx.text(label, size="1", font_weight="600" ),
            align="center",
            width="100%",
        ),
        href=href,
        width="100%",
        padding="0.2em 1em",
        _hover={
            "opacity": "1",
            "text_decoration": "none",
            "color": rx.color("teal", 11),
        },
        color=rx.cond(is_active, rx.color("teal", 10), rx.color("indigo", 9)),
        bg=rx.cond(is_active, rx.color("slate",2), rx.color("sand", 1)),
        #border_bottom=f"1px solid {rx.color('accent', 5)}",
        on_click=AppState.close_sidebar, # Close mobile menu on click
    )
