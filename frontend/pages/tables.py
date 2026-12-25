import reflex as rx

# One place to change the accent color (any Radix color name)
ACCENT = "iris"

# Dummy data — swap this for your DB query results later
TABLES = [
    {"id": 1, "name": "actor", "description": "Actors in the Sakila DB.", "primary_key": "actor_id", "foreign_key": None},
    {"id": 2, "name": "address", "description": "Street addresses for customers, staff and stores.", "primary_key": "address_id", "foreign_key": None},
    {"id": 3, "name": "category", "description": "Film categories (Action, Comedy, ...).", "primary_key": "category_id", "foreign_key": None},
    {"id": 4, "name": "film", "description": "The main film catalog.", "primary_key": "film_id", "foreign_key": None},
]


def _row(t: dict) -> rx.Component:
    return rx.table.row(
        rx.table.cell(
            rx.badge(
                t["id"].to_string(),
                color_scheme=ACCENT,
                variant="soft",
                radius="full",
                size="1",
            ),
            width="72px",
        ),
        rx.table.cell(
            rx.text(t["name"], weight="medium"),
        ),
        rx.table.cell(
            rx.text(t["description"], color=rx.color("gray", 11)),
        ),
        rx.table.cell(
            rx.text(t["primary_key"], color=rx.color("gray", 11)),
        ),
        rx.table.cell(
            rx.text(t["foreign_key"], color=rx.color("gray", 11)),
        ),

        _hover={"background_color": rx.color("gray", 3)},
        transition="background-color 120ms ease",
    )


def tables() -> rx.Component:
    return rx.vstack(
        # ---- Header ----
        rx.vstack(
            rx.heading(
                "Sakila DB Tables",
                size="7",
                weight="bold",
                width="100%",
                text_align=rx.breakpoints(initial="center", sm="left"),
            ),
            rx.text(
                "Browse every table in the Sakila database.",
                size="2",
                color=rx.color("gray", 10),
                width="100%",
                text_align=rx.breakpoints(initial="center", sm="left"),
            ),
            spacing="1",
            width="100%",
        ),

        # ---- Table card ----
        rx.box(
            rx.table.root(
                rx.table.header(
                    rx.table.row(
                        rx.table.column_header_cell("ID", width="72px"),
                        rx.table.column_header_cell("Name"),
                        rx.table.column_header_cell("Description"),
                        rx.table.column_header_cell("Primary Key"),
                        rx.table.column_header_cell("Foreign Key"),
                    )
                ),
                rx.table.body(
                    rx.foreach(TABLES, _row),
                ),
                variant="surface",
                size="3",
                width="100%",
            ),
            width="100%",
            border=f"1px solid {rx.color('gray', 5)}",
            border_radius="12px",
            overflow="hidden",           # keeps header corners rounded
            background_color=rx.color("gray", 1),
            box_shadow=(
                "0 1px 2px rgba(0,0,0,0.04), "
                "0 8px 24px rgba(0,0,0,0.06)"
            ),
        ),

        spacing="4",
        align="start",
        width="100%",
        
        margin="0 auto",
        padding=rx.breakpoints(initial="1em", sm="2em"),
    )

