import reflex as rx
from frontend.styles.style_dictionary import global_style

# ----------------------------------------------------------------------------
# Sparkline (optional)
# ----------------------------------------------------------------------------
def _sparkline(data: list[dict], data_key: str, accent: str) -> rx.Component:
    return rx.box(
        rx.recharts.responsive_container(
            rx.recharts.area_chart(
                rx.recharts.area(
                    data_key=data_key,
                    stroke=rx.color(accent, 9),
                    fill=rx.color(accent, 6),
                    fill_opacity=0.28,
                    stroke_width=2,
                    type="monotone",
                    dot=False,
                    is_animation_active=True,
                ),
                data=data,
                margin={"top": 4, "right": 0, "bottom": 0, "left": 0},
            ),
            width="100%",
            height="100%",
        ),
        width="88px",
        height="36px",
        flex_shrink="0",
    )


# ----------------------------------------------------------------------------
# KPI Card
# ----------------------------------------------------------------------------
def kpi_card(
    label: str,
    value: str,
    delta: str | None = None,
    positive: bool = True,
    icon: str = "activity",
    accent: str = "indigo",
    caption: str = "vs last month",
    spark: list[dict] | None = None,
    spark_key: str = "v",
) -> rx.Component:
    tone = "green" if positive else "red"

    return rx.box(
        rx.vstack(
            # ---- header: icon tile + label ---------------------------------
            rx.hstack(
                rx.box(
                    rx.icon(icon, size=30, color=rx.color(accent, 11)),
                    width="40px",
                    height="40px",
                    display="flex",
                    align_items="center",
                    justify_content="center",
                    flex_shrink="0",
                ),
                rx.text(
                    label,
                    size="4",
                    weight="medium",
                    color=rx.color("teal", 11),
                    style={"letter_spacing": "0.01em"},
                ),
                spacing="2",
                align="center",
                width="100%",
            ),

            # ---- big number ------------------------------------------------
            rx.text(
                value,
                size="7",
                weight="bold",
                color=rx.color("teal", 10),
                style={"letter_spacing": "-0.02em", "line_height": "1.15"},
            ),

            # ---- delta pill + caption + sparkline ---------------------------
            rx.hstack(
                rx.cond(
                    delta is not None,
                    rx.hstack(
                        rx.icon(
                            "arrow-up-right" if positive else "arrow-down-right",
                            size=13,
                        ),
                        rx.text(delta, size="2", weight="bold"),
                        spacing="1",
                        align="center",
                        padding="2px 8px",
                        border_radius="full",
                        bg=rx.color(tone, 3),
                        color=rx.color(tone, 11),
                        width="fit-content",
                    ),
                    rx.fragment(),
                ),
                rx.text(caption, size="1", color=rx.color("gray", 11)),
                rx.spacer(),
                _sparkline(spark, spark_key, accent) if spark else rx.fragment(),
                width="100%",
                align="center",
                spacing="2",
            ),

            spacing="3",
            align="start",
            width="100%",
        ),

        # ---- card shell ----------------------------------------------------        
        width=rx.breakpoints(
            initial= "100%",
            sm="80%"
            ),
        padding="20px",
        bg=rx.color_mode_cond(light="#FFF3F3", dark="#101216"),
        style={
                **global_style["@keyframes emergeSlow"],
                "animation": global_style["animation_emerge_slow"],
                "will_change": global_style["will_change_emerge_slow"],
            },
        box_shadow="0 1px 2px 4px rgba(16,24,40,0.04), 0 1px 3px rgba(16,24,40,0.06)",
        transition="transform .18s ease, box-shadow .18s ease, border-color .18s ease",
        _hover={
            "transform": "translateY(-2px)",
            "box_shadow": "0 10px 28px rgba(16,24,40,0.10)",
            "border_color": rx.color("accent", 6),
        },        
    )