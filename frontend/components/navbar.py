import reflex as rx
from frontend.states.auth import AuthState
from frontend.components.navigation_menus import  navbar_link

def navbar()->rx.Component:
    return rx.vstack(
         rx.desktop_only(
                rx.hstack(
                    # Navbar logo and Name
                    rx.hstack(
                        rx.image(
                            src= rx.asset("logo.svg"),
                            alt="Sakila Rover",
                            width="2em",
                        ),
                        rx.vstack(
                    rx.heading("Sakila Rover", as_="h3", size="4", weight="bold",color=rx.color("teal",shade=11),trim="both"),
                            rx.heading("The Sakila DB explorer", as_='h5', size="1", color=rx.color("sage",shade=11), weight="bold",trim="both")
                        ),
                        align_items="center",
                        height="100%",
                        padding_left="0.7em",
                    ),

                    rx.cond(AuthState.is_authenticated,
                            rx.menu.root(
                                rx.text(AuthState.is_authenticated),
                                rx.menu.trigger(rx.button(AuthState.user_initial,
                                                          size="2", radius="full", bg="teal",
                                                          color="white", shade=11, cursor="pointer")),
                                rx.menu.content(
                                    rx.menu.item("Profile"),
                                    rx.menu.separator(),
                                    rx.menu.item("Log out"),
                                ),
                                # rx.text(AuthState.is_authenticated),
                            ),  # end dropdown menus
                            rx.hstack(
                                rx.link("Login", size="2", href="/login", color=rx.color("teal", shade=11),
                                        weight="bold"),
                                rx.link("Sign Up", size="2", href="/signup", color=rx.color("teal", shade=11),
                                        weight="bold"),
                                align="center",
                                height="2rem",
                                )
                            ),
                    #width="100%",
                    justify="between",
                    align="center",
                ), # end vstack wrapper
                width="100%",
                #justify="between",
                padding_right="0.7em",
        ), # end desktop only component

        rx.vstack(
                rx.mobile_and_tablet(
                    rx.hstack(
                        rx.hstack(
                            rx.image(
                                src=rx.asset("logo.svg"),
                                alt="Sakila Rover",
                                width="2em",
                            ),
                            rx.vstack(
                            rx.heading("Sakila Rover", as_="h3", size="4", weight="bold",
                                       color=rx.color("teal", shade=11), trim="both"),
                                    rx.heading("The Sakila DB explorer", as_='h5', size="1", color=rx.color("sage", shade=11),
                                       weight="bold", trim="both")
                            ),
                    ),
                    rx.hstack(
                        rx.cond(AuthState.is_authenticated,
                                rx.menu.root(
                                    rx.menu.trigger(rx.button(AuthState.user_initial, size="2", radius="full", bg="teal", color="white", shade=11)),
                                    rx.menu.content(
                                        rx.menu.item("Profile"),
                                        rx.menu.separator(),
                                        rx.menu.item("Log out"),
                                        ), # menu content
                                    ), # end trigger root
                                rx.hstack(
                                        rx.link("Login",size="2", href="/login",color=rx.color("teal", shade=11), weight="bold"),
                                        rx.link("Sign Up",size="2", href="/signup",color=rx.color("teal", shade=11), weight="bold"),
                                        align="center",
                                        height="2rem",
                                )
                                ), # end conditional block
                            width="50%",
                            justify="end",
                            padding_right="0.7em",
                        ), # end dropdown menu wrapper stack
                    justify="between",
                    width="100%",
                ),
                    justify="between",
                    width="100%",
            ),
                width="100%",
        ), # end mobile and tablet only component
            padding_top="0.3em",
            padding_bottom="0.2em",
            padding_left="0.8em",
            box_shadow=f"0 2px 6px {rx.color('slate', 8)}",
            width="100%",
            justify="between",
)
