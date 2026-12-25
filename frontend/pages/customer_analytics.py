import reflex as rx

from frontend.components.kpi_card import kpi_card
from frontend.states.customer import CustomerState, CountryRow
from frontend.components.kpi_header import kpi_header



def _country_row(country:rx.Var[CountryRow]):
    """Render one entry of top_five_countries."""
    return rx.vstack(                
                rx.hstack(
                    rx.hstack(                    
                        rx.image(src=country["FLAG"],alt="flag"),                    
                        rx.text(country["COUNTRY"], 
                                weight="bold", 
                                font_size="11px",  
                                color=rx.color("indigo",12)
                        ), 
                        width="15rem",
                        align="center"               
                    ),
                    rx.progress(
                            value=(country["COUNT"]),
                            size="3",
                            variant="classic",
                            color_scheme="teal",
                            high_contrast=False,
                            radius="full",
                        ),           
                    rx.text(country["COUNT"].to(str)+"%", size="2", weight="bold", color=rx.color("teal",11)),
                    width="100%",    
                    height="1.2rem",            
                    transition="transform .18s ease, box-shadow .18s ease, border-color .18s ease",
                    _hover={
                        "transform": "translateY(-2px)",
                        #"box_shadow": "0 10px 28px rgba(16,24,40,0.10)",
                        "border_color": rx.color("accent", 6),
                        },
                    align="center",
                    animation="fadeIn 0.8s ease-out forwards"
        )
    )
    

def customer_summary():
    return rx.vstack(
                rx.hstack(
                    rx.icon("trending_up", color=rx.color("teal",11)),
                    rx.heading("Customer Analytics",size="4"),            
                    box_shadow="0px 1px 0px rgba(0, 0, 0, 0.1)",            
                    color=rx.color("indigo", 12),
                    margin_bottom="0.5em",            
                    align="center",
                    justify="center",
                    padding="0.5em",
                    width="100%",
                ),

                rx.grid( 
                        rx.vstack(
                            kpi_header(label="Top 5 Countries", icon="crown", subtitle="Customer Base by percentage"),
                            rx.foreach(CustomerState.top_five_countries, _country_row), 
                            box_shadow= "2px 2px 2px 2px rgba(16,24,40,0.10)",
                            align="center",
                            padding_top="1em",
                            padding_bottom="1em",
                            style={
                                "@keyframes emergeSlow": {
                                    "0%": {
                                        "opacity": "0",
                                        "transform": "translateY(14px) scale(0.985)",
                                        },
                                    "100%": {
                                        "opacity": "1",
                                        "transform": "translateY(0) scale(1)",
                                        },
                                },
                            "animation": "emergeSlow 0.9s cubic-bezier(0.22, 1, 0.36, 1) both",
                            "will_change": "transform, opacity",
                            },                            
                        ),      
                        kpi_card(
                            label="Total Customers",
                            value=CustomerState.total_rows,
                            delta="+5%",
                            positive=True,
                            icon="users",
                            accent="blue",
                        ),            
                    gap="1rem",   
                    grid_template_columns=[
                        "1fr",
                        "repeat(1, 1fr)",
                        "repeat(2, 1fr)",
                        "repeat(2, 1fr)",
                        "repeat(3, 1fr)",
                    ],   
                    width="100%", 
                    padding="1em",
                    
                ), #end grid layout  
        width="100%",                     
        ) #end vstack grid wrapper      

