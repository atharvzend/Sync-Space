# UI Styles and Constants for Collaboration Tool

# Color Palette
COLORS = {
    'primary': '#2196F3',
    'primary_dark': '#1976D2',
    'primary_light': '#BBDEFB',
    'accent': '#4CAF50',
    'accent_dark': '#388E3C',
    'warning': '#FF9800',
    'error': '#F44336',
    'background': '#F5F5F5',
    'surface': '#FFFFFF',
    'text_primary': '#212121',
    'text_secondary': '#757575',
    'text_light': '#FAFAFA',
    'divider': '#E0E0E0',
}

# Font Configurations
FONTS = {
    'title': ('Arial', 24, 'bold'),
    'heading': ('Arial', 16, 'bold'),
    'subheading': ('Arial', 14, 'bold'),
    'body': ('Arial', 11),
    'body_bold': ('Arial', 11, 'bold'),
    'small': ('Arial', 9),
    'button': ('Arial', 11, 'bold'),
}

# Button Styles
BUTTON_STYLES = {
    'primary': {
        'bg': COLORS['primary'],
        'fg': 'white',
        'activebackground': COLORS['primary_dark'],
        'cursor': 'hand2',
    },
    'accent': {
        'bg': COLORS['accent'],
        'fg': 'white',
        'activebackground': COLORS['accent_dark'],
        'cursor': 'hand2',
    },
    'danger': {
        'bg': COLORS['error'],
        'fg': 'white',
        'activebackground': '#D32F2F',
        'cursor': 'hand2',
    },
    'secondary': {
        'bg': COLORS['text_secondary'],
        'fg': 'white',
        'activebackground': '#616161',
        'cursor': 'hand2',
    }
}

# Padding and Spacing
SPACING = {
    'xs': 5,
    'sm': 10,
    'md': 15,
    'lg': 20,
    'xl': 30,
}

# Component Dimensions
DIMENSIONS = {
    'sidebar_width': 220,
    'topbar_height': 50,
    'toolbar_height': 60,
    'statusbar_height': 30,
    'button_width': 10,
}

# Emoji and Icons
ICONS = {
    'workspace': '🏢',
    'chat': '💬',
    'whiteboard': '🎨',
    'tasks': '✅',
    'user': '👤',
    'lock': '🔒',
    'add': '+',
    'delete': '✖',
    'check': '✓',
}

def apply_button_style(button, style_name='primary'):
    """Apply a predefined style to a button widget"""
    if style_name in BUTTON_STYLES:
        style = BUTTON_STYLES[style_name]
        for key, value in style.items():
            button.config(**{key: value})

def get_color(color_name):
    """Get a color from the palette"""
    return COLORS.get(color_name, '#000000')

def get_font(font_name):
    """Get a font configuration"""
    return FONTS.get(font_name, FONTS['body'])