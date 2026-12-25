import reflex as rx

from .pages import dashboard
from .components.sidebar import mobile_sidebar, desktop_sidebar

def layout(page: rx.Component) -> rx.Component:
    """The main SPA shell."""
    return rx.hstack(
        # Mobile Header (only visible on small screens)
        rx.box(
            rx.hstack(
                mobile_sidebar(),
                rx.heading("Sakila DB Scout", size="4"),
                align="center",
                width="100%",
                padding="1em",
                border_bottom=f"1px solid {rx.color('gray', 4)}",
            ),
            display=["block", "block", "block", "none", "none"], # Show only on mobile
            position="fixed",
            top="0",
            width="100%",
            bg=rx.color("gray", 1),
            z_index="50",
        ),
        
        # Desktop Sidebar
        desktop_sidebar(),
        
        # Main Content Area
        rx.box(
            page,
            flex="1",
            
            width="100%",
            height="100vh",
            overflow_y="auto",
            padding=["6em 1em 1em 1em", "6em 2em 2em 2em", "6em 2em 2em 2em", "2em", "2em"], # Top padding accounts for mobile header
        ),
        
        width="100%",
        align="start",
        spacing="0",
    )


def main() -> rx.Component:
    """The main app component."""
    return layout( dashboard())