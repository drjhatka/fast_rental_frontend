import reflex as rx

from frontend.components.navbar import navbar
from frontend.components.sidebar import mobile_sidebar, desktop_sidebar

def base_layout(page: rx.Component) -> rx.Component:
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