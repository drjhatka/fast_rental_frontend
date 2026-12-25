import reflex as rx

def kpi_header(
        label: str,
        icon: str | None = None,
        subtitle: str | None = None,
    ) ->rx.Component:
    """Reusable section header with optional icon and subtitle."""
    children = []
    
    if icon:
        children.append(rx.icon(icon, size=20, color= rx.color("tomato", 12)))

    text_block = [rx.heading(label, size="2")]
    if subtitle:
        text_block.append(
            rx.text(subtitle, size="1", color=rx.color("green", 12))
        )
    
    children.append(rx.vstack(*text_block, align="center", spacing="0"))
    return rx.hstack(
            *children,
            align="center",
            justify="center",            
            width="100%",
            padding="0.2em 0.2em",            
            color=rx.color("teal", 11),
            #box_shadow="0px 1px 0px rgba(0, 0, 0, 0.1)",
            #border=f"1px solid {rx.color('gray', 9)}",            
            animation="fadeIn 0.5s ease-out forwards"
        )