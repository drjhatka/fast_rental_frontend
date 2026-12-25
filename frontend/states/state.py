import reflex as rx

class AppState(rx.State):
    """The app state."""
    # State for the mobile sidebar drawer

    sidebar_open: bool = False

    @rx.event
    def set_sidebar_open(self, is_open: bool):
        self.sidebar_open = is_open
        
    @rx.event
    def toggle_sidebar(self):
        self.sidebar_open = not self.sidebar_open

    @rx.event
    def close_sidebar(self):
        self.sidebar_open = False