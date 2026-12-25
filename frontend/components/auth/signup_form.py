import reflex as rx

def signup_form() -> rx.Component:
    return rx.vstack(
        rx.card(
        rx.vstack(
            rx.flex(
                rx.hstack(

                    rx.link(
                        rx.tooltip(rx.icon("arrow-big-left", color=rx.color("teal", 11)), content="Back to Dashboard"),
                        href="/", cursor="pointer", color=rx.color("sage", 11), border="1px solid",
                        border_radius="100%"),
                    rx.hstack(
                        rx.icon("database-zap", size=25, color="teal", ),
                        rx.heading("Create Rover Account", size="5", as_="h5"),
                        margin_left="3em"
                    ),
                    width="100%",
                    height="auto",
                    align="center",
                ),
               rx.separator(),
                rx.hstack(
                    rx.text("Already registered?", size="3", text_align="left"),
                    rx.link("Sign in", href="/login", size="3"),
                    spacing="2",
                    opacity="0.8",
                    width="100%",
                ),
                justify="start",
                direction="column",
                spacing="4",
                width="100%",
            ),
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
                    placeholder="user@reflex.dev",
                    type="email",
                    size="3",
                    width="100%",
                ),
                justify="start",
                spacing="2",
                width="100%",
            ),
            rx.vstack(
                rx.text(
                    "Password",
                    size="3",
                    weight="medium",
                    text_align="left",
                    width="100%",
                ),
                rx.input(
                    rx.input.slot(rx.icon("lock")),
                    placeholder="Enter your password",
                    type="password",
                    size="3",
                    width="100%",
                ),
                justify="start",
                spacing="2",
                width="100%",
            ),
            rx.box(
                rx.checkbox(
                    "Agree to Terms and Conditions",
                    default_checked=True,
                    spacing="2",
                ),
                width="100%",
            ),
            rx.button("Register", size="3", width="100%"),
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
                    rx.text("GH", weight="bold"), variant="soft", size="3"
                ),
                rx.icon_button(
                    rx.text("f", weight="bold"), variant="soft", size="3"
                ),
                rx.icon_button(
                    rx.text("X", weight="bold"), variant="soft", size="3"
                ),
                spacing="4",
                direction="row",
                width="100%",
            ),
            spacing="6",
            width="100%",
        ),
        size="4",
        max_width="28em",
        width="100%",
    ),
    width="100%",
    justify="center",
    align="center",
)