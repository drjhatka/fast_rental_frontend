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

class LoginFormState(rx.State):
    username: str = ""
    password: str = ""
        
    @rx.event
    async def handle_login(form_data: dict):
        await AuthState.login(form_data)

        
def login_form() -> rx.Component:
    return rx.container(        
        rx.vstack(
            rx.hstack(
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
               
                direction="column",
                justify="center",
                spacing="4",
                width="100%",
                ),
                width= rx.breakpoints(initial="100%", sm="50%"),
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
                            margin_bottom="3em"
                    ),
                    width="100%",
                    spacing="5"
                ),
            rx.button("Sign in", type="submit", cursor="pointer", color_scheme="teal", size="3", width="100%"),
            on_submit= AuthState.login,
            #reset_on_submit=True,
            width=rx.breakpoints(initial="100%",sm="50%"),                                          
            ), # end form          
            justify ="center",
            align="center"
        ),  
        rx.hstack(
                rx.text("New Sakila User?", color=rx.color("teal",12), size="3", weight="bold", text_align="left"),
                rx.link("Sign up",color=rx.color("indigo",10), href="/signup", size="3", weight="medium"),
                spacing="2",
                opacity="0.8",
                margin_top="2em",
                width="100%",
                justify="center"
            ),               
    )