
import reflex as rx
import asyncio
from frontend.components.auth.input import create_text_input
from frontend.components.auth.password_field import create_password_field
from frontend.states.user import UserCreate
from frontend.states.customer import create_customer, RegisterResult
class SignupState(rx.State):
    error: str = ""
    signup_button_disabled: bool = False
    loading: bool = False
    
    @rx.event
    def set_loading(self, loading: bool):
        self.loading = loading
    
    @rx.event
    def set_signup_button_disabled(self, disabled: bool):
        self.signup_button_disabled = disabled
    
    @rx.event
    async def handle_signup(self, form_data: dict):
        self.set_loading(True)
        body = UserCreate(
            # build from form_data
            first_name=form_data.get("first_name"),
            last_name=form_data.get("last_name"),
            email=form_data.get("email"),
            username=form_data.get("email"),  # Assuming username is the same as email
            password=form_data.get("password"),
            role=form_data.get("role"),
            must_reset_password=False
        )
        # create short delay to show the button disabled state
        await asyncio.sleep(0.5)
        result,user= await create_customer(self,body)
        print(f"Signup user: {user}")
        if result is not RegisterResult.OK:
            self.error = result.name
            rx.toast.error(f"Signup failed: {result.name}")
            return
            
        else:
            self.error = ""
            yield rx.toast.success("Signup successful! Redirecting to login...")
            await asyncio.sleep(3)
            yield rx.redirect("/login")

   
def signup_form() -> rx.Component:
    return rx.vstack(
        rx.vstack(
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
                            #box_shadow=f"0 1px 3px 3px {rx.color("slate",7)}",                            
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
                rx.form(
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
                            "Select Role",
                            size="2",
                            weight="medium",
                            text_align="left",
                            width="30%",
                        ),
                        rx.select(
                            [
                                "CUSTOMER","STAFF",
                            ],
                            name ="role",
                            value = "CUSTOMER",
                            weight ="bold",
                            width="70%",
                            id="role-select",
                        ),
                        width="100%",
                        align="center",
                        margin_top="1em",
                        margin_bottom="0.5em",
                    ),
                    rx.hstack(
                        rx.button(rx.icon("book-user"),
                            rx.cond(SignupState.loading,  "Register","Creating account...",),
                            type="submit",
                            size="3",
                            width="70%",
                            cursor="pointer",
                            _disabled=SignupState.signup_button_disabled, 
                            ),
                        width="100%",
                        
                        justify="end",
                        margin_bottom="1em"                    
                    ),
                
                    width="100%",
                    on_submit=SignupState.handle_signup,
                ),
            ),
            rx.separator(),
            rx.hstack(
                rx.text("Already a Sakila User?", size="2", weight="bold"),  
                rx.link(rx.text("Sign In"),href="/login"),
                width="100%",
                justify="center",
                padding_top="1em"
            ),
            spacing="2",
            size="4",
            max_width="30em",
            width="100%",
            #padding="3em"
        ),
        width="100%",
        justify="center",
        align="center",
        
    )
