import reflex as rx
from frontend.components.auth.input import create_text_input
from frontend.components.auth.password_field import create_password_field


def signup_form() -> rx.Component:
    return rx.vstack(
        rx.hstack(
            rx.vstack(
                rx.flex(
                    rx.hstack(
                        rx.link(
                            rx.tooltip(
                                rx.icon("arrow-big-left", color=rx.color("teal", 11)),
                                content="Back to Dashboard",
                            ),
                            href="/",
                            cursor="pointer",
                            color=rx.color("sage", 11),
                            box_shadow=f"0 1px 3px 3px {rx.color("slate",7)}",                            
                        ),
                        rx.hstack(
                            rx.icon(
                                "database-zap",
                                size=25,
                                color="teal",
                            ),
                            rx.heading("Create a Sakila Account", size="5", as_="h5", color=rx.color("teal",12)),
                            margin_left="4em",
                        ),
                        width="100%",
                        height="auto",
                        align="center",
                        padding_top="2em",                       
                    ),
                    rx.separator(),                  
                    justify="start",
                    direction="column",
                    spacing="2",
                    width="100%",
                ),
                rx.vstack(
                    create_text_input(
                        "first_name", "First Name", "user", "Enter First name"
                    ),
                    create_text_input(
                        "last_name", "Last Name", "user", "Enter Last name"
                    ),
                    create_text_input(
                        "email", "Email", "mail", "Enter email address"
                    ),
                    create_password_field("password","2"),
                    width="100%",
                    margin_top="2em", 
                    spacing="4"
                ),
                rx.hstack(
                    rx.text(
                        "Register as",
                        size="2",
                        weight="medium",
                        text_align="left",
                        width="30%",
                    ),
                    rx.select(
                        [
                            "CUSTOMER","STAFF",
                        ],
                        value = "CUSTOMER",
                        weight ="bold",
                        width="70%",
                        
                    ),
                    width="100%",
                    align="center",
                    margin_top="1em",
                    margin_bottom="0.5em",
                ),
                rx.hstack(
                    rx.button(rx.icon("book-user"),
                        "Register", 
                        type="submit", 
                        size="3",
                        width="70%" 
                        ),
                    width="100%",
                    justify="end",
                    margin_bottom="1em"                    
                ),
                rx.separator(),
                rx.hstack(
                    rx.text("Already Registered?", size="2", weight="bold"),  
                    rx.link(rx.text("Sign In"),href="/login"),
                    width="100%",
                    justify="center",
                    padding_top="1em"
                ),
                spacing="2",
                width="100%",

            ),
            size="4",
            max_width="30em",
            width="100%",
            #padding="3em"
        ),
        width="100%",
        justify="center",
        align="center",
        
    )
