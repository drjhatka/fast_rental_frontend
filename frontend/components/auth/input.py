import reflex as rx


def create_text_input(
    name:str, label: str, icon:str, placeholder:str, type:str ="text", size: str = "2", weight: str = "medium", text_align: str = "left"
) -> rx.Component:
    return (
        rx.hstack(
            rx.text(
                label,
                size="2",
                weight="medium",
                text_align="left",
                color=rx.color("teal",12),
                width="30%",
            ),
            rx.input(
                rx.input.slot(rx.icon(icon), color=rx.color("teal",11)),
                name=name,
                placeholder=placeholder,
                type=type,
                size=size,
                width="70%",
            ),
            # justify="start",
            spacing="2",
            width="100%",
        ),
    )
