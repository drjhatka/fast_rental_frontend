import reflex as rx

config = rx.Config(
    app_name="frontend",
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.TailwindV4Plugin(),
        rx.plugins.RadixThemesPlugin(),
    ],
    backend_port=8001,
    api_url="http://localhost:8001",
    cors_allowed_origins=["http://localhost:3000"]
)