import reflex as rx

def kpi_header(
        label: str,
        icon: str | None = None,
        subtitle: str | None = None,
    ) ->rx.Component:
    """Reusable section header with optional icon and subtitle."""
    children = []
    
    if icon:
        children.append(rx.icon(icon, size=20, color= rx.color("crimson", 10)))

    text_block = [rx.heading(label, size="2")]
    if subtitle:
        text_block.append(
            rx.text(subtitle, size="1", color=rx.color("green", 12))
        )
    
    children.append(rx.vstack(*text_block, align="start", spacing="0"))
    return rx.hstack(
            *children,
            align="center",            
            width="100%",
            padding="0.2em 0.2em",            
            color=rx.color("teal", 11),
            box_shadow="0px 1px 0px rgba(0, 0, 0, 0.1)",
            #border=f"1px solid {rx.color('gray', 9)}",            
            animation="fadeIn 0.5s ease-out forwards"
        )

def analytics_header(
        label: str,
        icon: str | None = None,
        subtitle: str | None = None,
    ) -> rx.Component:
    """Reusable section header with optional icon and subtitle."""
    children = []

    if icon:
        children.append(rx.icon(icon, size=40))

    text_block = [rx.heading(label, size="3")]
    if subtitle:
        text_block.append(
            rx.text(subtitle, size="2", color=rx.color("green", 12))
        )

    children.append(rx.vstack(*text_block, align="start", spacing="0"))

    return rx.hstack(
        *children,
        align="center",
        spacing="3",
        width="100%",
        padding="0.25em 1em",
        border_radius="md",
        #background_color=rx.color("gray", 4),
        color=rx.color("indigo", 12),
        #box_shadow="10px 4px 10px rgba(0, 0, 0, 0.1)",
        border=f"1px solid {rx.color('gray', 3)}",
        #margin_bottom="0.5em",
        animation="fadeIn 0.5s ease-out forwards"
    )