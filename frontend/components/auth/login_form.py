import reflex as rx
from frontend.states.auth import AuthState

class PasswordVisibleState(rx.State):
    password_visible :bool = False

    @rx.event
    def setpassword_visible(self):
        self.password_visible = True

    @rx.event
    def toggle_password_visible(self):
        self.password_visible = not self.password_visible

def login_form() -> rx.Component:
    return rx.vstack(
        rx.card(
        rx.vstack(
            rx.flex(
                rx.hstack(
                    rx.link(rx.tooltip(rx.icon("arrow-big-left", color=rx.color("teal",11)),content="Back to Dashboard"), href="/", cursor="pointer", color=rx.color("sage", 11), border="1px solid", border_radius="100%"),
                            rx.hstack(
                            rx.icon("database-zap", size=25, color="teal", ),
                                rx.heading("Sakila Rover Login", size="5", as_="h5"),
                                margin_left="3em"
                            ),
                            width = "100%",
                            height = "auto",
                            align = "center",
                ),
                rx.separator(),

                rx.hstack(
                    rx.text("New here?", size="3", text_align="left"),
                    rx.link("Sign up", href="/signup", size="3"),
                    spacing="2",
                    opacity="0.8",
                    width="100%",
                ),
                justify="start",
                direction="column",
                spacing="4",
                width="100%",
            ),
            rx.form(
            rx.vstack(
                rx.text(
                    "Email address",
                    size="3",
                    weight="medium",
                    text_align="left",
                    width="100%",
                ),
                rx.input(
                    rx.input.slot(rx.icon("user")),
                    placeholder="user@example.com",
                    name="username",
                    type="email",
                    size="3",
                    width="100%",
                ),
                spacing="2",
                justify="start",
                width="100%",
            ),
            rx.vstack(
                rx.input(
                    rx.input.slot(rx.icon("lock")),
                    rx.input.slot(
                        rx.icon(
                            rx.cond(PasswordVisibleState.password_visible, "eye", "eye-closed"),
                                                on_click=lambda: PasswordVisibleState.toggle_password_visible,
                                                cursor="pointer",
                            )
                        ),
                        placeholder="Enter your password",
                        name="password",
                        type=rx.cond(PasswordVisibleState.password_visible,"text","password"),
                        size="3",
                        spacing="2",
                        width="100%",
                ),
                width="100%",
            ),
            rx.button("Sign in", type="submit", cursor="pointer", color_scheme="teal", size="3", width="100%"),
                on_submit=AuthState.login,
                #reset_on_submit=True,
            ), # end form
            rx.hstack(
                rx.divider(margin="0"),
                rx.text(
                    "Or continue with", white_space="nowrap", weight="medium"
                ),
                rx.divider(margin="0"),
                align="center",
                width="100%",
            ),
            rx.center(
                rx.icon_button(
                    rx.text("G", weight="bold"), variant="ghost", size="4"
                ),
                rx.icon_button(
                    rx.text("f", weight="bold"), variant="ghost", size="3"
                ),
                rx.icon_button(
                    rx.text("X", weight="bold"), variant="ghost", size="3"
                ),
                spacing="4",
                direction="row",
                width="100%",
            ),
            spacing="6",
            width="100%",
        ),
        max_width="25em",
        width="100%",
        style={"--card-border-radius": "0px"},
        border="none"
    ),
        align="center",
        justify="center",
        margin_top="2em"
    )