import reflex as rx


class PasswordVisibleState(rx.State):
    password_visible: bool = False

    @rx.event
    def setpassword_visible(self):
        self.password_visible = True

    @rx.event
    def toggle_password_visible(self):
        self.password_visible = not self.password_visible


def create_password_field(
            name:str,
            size:str ="2"
        ) -> rx.Component:
        return (
            rx.hstack(
                rx.text("Password", 
                        size="2", 
                        weight="medium",  
                        color=rx.color("teal",12),
                        width="30%"
                        ),
                rx.input(
                    rx.input.slot(rx.icon("lock"), size=1, color=rx.color("teal", 11)),
                    rx.input.slot(
                        rx.icon(
                            rx.cond(
                                PasswordVisibleState.password_visible, "eye", "eye-closed"
                            ),
                            on_click=lambda: PasswordVisibleState.toggle_password_visible,
                            cursor="pointer",
                            color=rx.color("teal", 11)
                        )
                    ),
                    placeholder="Enter your password",
                    name=name,
                    type=rx.cond(PasswordVisibleState.password_visible, "text", "password"),
                    size=size,                    
                    width="70%",                    
                ),
                width="100%",
                align="center"
            )
)
