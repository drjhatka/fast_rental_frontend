# style={
#     

"""App wise style dictionary"""

global_style = {   
        # Font family and font sizes
        "font_family": "'Plus Jakarta Sans', sans-serif",
        "--default-font-family": "'Plus Jakarta Sans', sans-serif",
        "--heading-font-family": "'Plus Jakarta Sans', sans-serif",
        "--code-font-family": "'JetBrains Mono', monospace",
    
        # Override Radix Themes global text scale:
        "--font-size-1": "11px",
        "--font-size-2": "13px",  # Default small text / table cells (normally 14px)
        "--font-size-3": "15px",  # Default body text (normally 16px)
        "--font-size-4": "17px",
        "--font-size-5": "20px",
        "-webkit-font-smoothing": "antialiased",
        "-moz-osx-font-smoothing": "grayscale",
    
    
        # dashboard cards animation on load    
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
        "animation_emerge_slow": "emergeSlow 0.9s cubic-bezier(0.22, 1, 0.36, 1) both",
        "will_change_emerge_slow": "transform, opacity",
    
}