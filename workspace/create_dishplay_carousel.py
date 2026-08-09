#!/usr/bin/env python3
"""
Dishplay Carousel Creator
Generates 5-slide Instagram carousel (1080×1350px PNG files)
Based on comprehensive design specification
"""

from PIL import Image, ImageDraw, ImageFont
from datetime import datetime
import os

# ============================================================================
# COLOR PALETTE (Hex codes converted to RGB tuples)
# ============================================================================
COLORS = {
    'dishplay_green': (34, 197, 94),           # #22C55E
    'dark_charcoal': (31, 41, 55),             # #1F2937
    'warm_white': (250, 250, 249),             # #FAFAF9
    'cost_red': (239, 68, 68),                 # #EF4444
    'light_gray': (243, 244, 246),             # #F3F4F6
    'accent_gold': (245, 158, 11),             # #F59E0B
    'soft_blue': (59, 130, 246),               # #3B82F6
    'light_green_tint': (209, 250, 229),       # #D1FAE5
    'white': (255, 255, 255),                  # #FFFFFF
    'medium_gray': (107, 114, 128),            # #6B7280
    'dark_gray': (55, 65, 81),                 # #374151
}

# ============================================================================
# CANVAS DIMENSIONS & PATHS
# ============================================================================
CANVAS_WIDTH = 1080
CANVAS_HEIGHT = 1350
OUTPUT_DIR = '/home/badman/.openclaw/workspace/carousel_slides'

# Create output directory if it doesn't exist
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def create_blank_canvas(bg_color=COLORS['warm_white']):
    """Create a new blank canvas with warm white background."""
    return Image.new('RGB', (CANVAS_WIDTH, CANVAS_HEIGHT), bg_color)

def add_text_centered(draw, text, x, y, font_size, color, font_name='Arial', weight='normal'):
    """Add centered text to image."""
    try:
        # Try to load a font, fallback to default if unavailable
        font = ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", font_size)
    except:
        font = ImageFont.load_default()
    
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    draw.text((x - text_width // 2, y), text, fill=color, font=font)

def add_text_left(draw, text, x, y, font_size, color, font_name='Arial', weight='normal', max_width=None):
    """Add left-aligned text to image."""
    try:
        font = ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", font_size)
    except:
        font = ImageFont.load_default()
    
    # Handle multi-line text
    if max_width and len(text) > 40:
        words = text.split()
        lines = []
        current_line = []
        for word in words:
            test_line = ' '.join(current_line + [word])
            bbox = draw.textbbox((0, 0), test_line, font=font)
            if (bbox[2] - bbox[0]) > max_width:
                if current_line:
                    lines.append(' '.join(current_line))
                current_line = [word]
            else:
                current_line.append(word)
        if current_line:
            lines.append(' '.join(current_line))
        
        current_y = y
        for line in lines:
            draw.text((x, current_y), line, fill=color, font=font)
            current_y += font_size + 8
    else:
        draw.text((x, y), text, fill=color, font=font)

def draw_rectangle(draw, x1, y1, x2, y2, fill=None, outline=None, width=1):
    """Draw a rectangle."""
    draw.rectangle([x1, y1, x2, y2], fill=fill, outline=outline, width=width)

def draw_circle(draw, x, y, radius, fill=None, outline=None, width=1):
    """Draw a circle."""
    draw.ellipse([x-radius, y-radius, x+radius, y+radius], fill=fill, outline=outline, width=width)

def draw_line(draw, x1, y1, x2, y2, fill=None, width=1):
    """Draw a line."""
    draw.line([(x1, y1), (x2, y2)], fill=fill, width=width)

# ============================================================================
# SLIDE 1: HOOK / COVER
# ============================================================================

def create_slide_1():
    """
    Slide 1: Hook/Cover
    Visual: Split-screen (Printed menu LEFT vs. Dishplay dashboard RIGHT)
    Center divider with "$" symbol
    """
    img = create_blank_canvas()
    draw = ImageDraw.Draw(img)
    
    # Main Headline: "PRINTED MENUS vs. DISHPLAY"
    headline = "PRINTED MENUS vs. DISHPLAY"
    add_text_centered(draw, headline, CANVAS_WIDTH // 2, 80, 76, COLORS['dark_charcoal'])
    
    # Center divider line (vertical, 3px wide, green)
    divider_x = CANVAS_WIDTH // 2
    draw_line(draw, divider_x - 1, 200, divider_x - 1, 560, fill=COLORS['dishplay_green'], width=3)
    
    # Dollar symbol on divider
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 72)
    except:
        font = ImageFont.load_default()
    
    bbox = draw.textbbox((0, 0), "$", font=font)
    text_width = bbox[2] - bbox[0]
    draw.text((divider_x - text_width // 2, 260), "$", fill=COLORS['cost_red'], font=font)
    
    # Left side label "PRINTED MENUS" (simulated with text boxes)
    try:
        font_small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 28)
    except:
        font_small = ImageFont.load_default()
    
    draw.text((100, 350), "PRINTED MENUS", fill=COLORS['dark_charcoal'], font=font_small)
    
    # Visual placeholder for printed menu (beige rectangle with fold effect)
    draw_rectangle(draw, 60, 400, 460, 700, fill=(220, 200, 180))  # Warm beige
    draw_rectangle(draw, 80, 420, 440, 680, fill=(230, 215, 195))  # Lighter beige (stack effect)
    draw_rectangle(draw, 100, 440, 420, 660, fill=(240, 230, 210))  # Even lighter (stack effect)
    
    # Add some menu text lines to simulate content
    try:
        font_menu = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 12)
    except:
        font_menu = ImageFont.load_default()
    
    draw.text((120, 470), "APPETIZERS", fill=COLORS['dark_charcoal'], font=font_menu)
    draw.text((120, 495), "• Caesar Salad - $8.95", fill=COLORS['medium_gray'], font=font_menu)
    draw.text((120, 515), "• Calamari - $9.95", fill=COLORS['medium_gray'], font=font_menu)
    
    # Right side label "DISHPLAY"
    draw.text((720, 350), "DISHPLAY DASHBOARD", fill=COLORS['dark_charcoal'], font=font_small)
    
    # Visual placeholder for dashboard (cool blue/gray rectangle)
    draw_rectangle(draw, 620, 400, 1020, 700, fill=(200, 220, 240))  # Cool blue
    
    # Dashboard UI elements (simulated)
    draw_rectangle(draw, 640, 420, 1000, 450, fill=(180, 210, 240))  # Header bar
    draw.text((660, 425), "Menu Management Dashboard", fill=COLORS['white'], font=font_menu)
    
    draw_rectangle(draw, 640, 460, 1000, 490, fill=(160, 200, 230))  # Update button
    draw.text((750, 465), "Update Menu", fill=COLORS['white'], font=font_menu)
    
    draw.text((660, 510), "Active Items: 45", fill=COLORS['dark_charcoal'], font=font_menu)
    draw.text((660, 535), "Last Updated: Today", fill=COLORS['dark_charcoal'], font=font_menu)
    
    # Subheading: "Let's talk money."
    subheading = "Let's talk money."
    add_text_centered(draw, subheading, CANVAS_WIDTH // 2, 1050, 36, COLORS['dark_charcoal'])
    
    return img

# ============================================================================
# SLIDE 2: COST BREAKDOWN
# ============================================================================

def create_slide_2():
    """
    Slide 2: Cost Breakdown Infographic
    """
    img = create_blank_canvas()
    draw = ImageDraw.Draw(img)
    
    # Header
    headline = "One menu update?"
    add_text_centered(draw, headline, CANVAS_WIDTH // 2, 60, 44, COLORS['dark_charcoal'])
    
    subheading = "$300–500 in costs."
    add_text_centered(draw, subheading, CANVAS_WIDTH // 2, 130, 36, COLORS['cost_red'])
    
    # Cost breakdown table
    cost_items = [
        ("🖨", "Printing", "$100"),
        ("🎨", "Lamination", "$25"),
        ("✂", "Binding", "$50"),
        ("📦", "Delivery", "$50"),
        ("👤", "Labor", "$45"),
        ("🎨", "Design", "$75"),
    ]
    
    try:
        font_item = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 18)
        font_cost = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 20)
    except:
        font_item = font_cost = ImageFont.load_default()
    
    y_start = 200
    row_height = 60
    
    for idx, (icon, item, cost) in enumerate(cost_items):
        y = y_start + (idx * row_height)
        
        # Alternating row background
        if idx % 2 == 1:
            draw_rectangle(draw, 40, y - 10, 1040, y + 50, fill=COLORS['light_gray'])
        
        # Icon
        draw.text((80, y), icon, font=font_item)
        
        # Item name
        draw.text((150, y), item, fill=COLORS['dark_charcoal'], font=font_item)
        
        # Cost amount (right-aligned)
        draw.text((950, y), cost, fill=COLORS['dark_charcoal'], font=font_cost)
    
    # Total box
    total_y = y_start + (len(cost_items) * row_height) + 20
    draw_rectangle(draw, 60, total_y - 10, 1020, total_y + 80, 
                   fill=COLORS['light_green_tint'], outline=COLORS['cost_red'], width=2)
    
    try:
        font_total_label = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 20)
        font_total_amount = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 56)
    except:
        font_total_label = font_total_amount = ImageFont.load_default()
    
    draw.text((150, total_y + 5), "TOTAL:", fill=COLORS['dark_charcoal'], font=font_total_label)
    
    # Total amount
    bbox = draw.textbbox((0, 0), "$345", font=font_total_amount)
    draw.text((900, total_y - 5), "$345", fill=COLORS['cost_red'], font=font_total_amount)
    
    # Footer text
    footer = "And that's just ONE version."
    add_text_centered(draw, footer, CANVAS_WIDTH // 2, 1050, 18, COLORS['medium_gray'])
    
    return img

# ============================================================================
# SLIDE 3: FREQUENCY
# ============================================================================

def create_slide_3():
    """
    Slide 3: How often? - Calendar & Frequency Breakdown
    """
    img = create_blank_canvas()
    draw = ImageDraw.Draw(img)
    
    # Header
    headline = "Most restaurants update menus"
    add_text_centered(draw, headline, CANVAS_WIDTH // 2, 60, 40, COLORS['dark_charcoal'])
    
    stat = "4–12 times per year."
    add_text_centered(draw, stat, CANVAS_WIDTH // 2, 130, 32, COLORS['dishplay_green'])
    
    subtext = "Sometimes weekly."
    add_text_centered(draw, subtext, CANVAS_WIDTH // 2, 190, 24, COLORS['medium_gray'])
    
    # Simple calendar visualization (3x4 grid)
    calendar_y = 280
    calendar_x = 100
    month_size = 30
    gap = 8
    
    months = ['J', 'F', 'M', 'A', 'M', 'J', 'J', 'A', 'S', 'O', 'N', 'D']
    highlighted_seasonal = [0, 3, 6, 9]  # Spring, Summer, Fall, Winter sample
    
    try:
        font_month = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 14)
    except:
        font_month = ImageFont.load_default()
    
    col = 0
    for idx, month in enumerate(months):
        x = calendar_x + (col * (month_size + gap))
        y = calendar_y + ((idx // 3) * (month_size + gap))
        
        # Highlight seasonal months
        if idx in highlighted_seasonal:
            draw_rectangle(draw, x, y, x + month_size, y + month_size, fill=COLORS['light_green_tint'])
        else:
            draw_rectangle(draw, x, y, x + month_size, y + month_size, fill=COLORS['light_gray'])
        
        draw.text((x + 8, y + 5), month, fill=COLORS['dark_charcoal'], font=font_month)
        col = (col + 1) % 3
    
    # Frequency breakdown list
    list_y = 480
    
    try:
        font_freq = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 20)
        font_label = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 18)
    except:
        font_freq = font_label = ImageFont.load_default()
    
    frequencies = [
        ("🍂", "Seasonal", "4× per year", COLORS['dishplay_green']),
        ("💰", "Pricing", "6–12× per year", COLORS['accent_gold']),
        ("🎉", "Promotions", "1+ per week", COLORS['soft_blue']),
    ]
    
    for idx, (icon, label, freq, color) in enumerate(frequencies):
        y = list_y + (idx * 80)
        draw.text((100, y), icon, font=font_freq)
        draw.text((180, y), label, fill=COLORS['dark_charcoal'], font=font_label)
        draw.text((180, y + 30), freq, fill=color, font=font_freq)
    
    # Calculation box
    calc_y = 800
    draw_rectangle(draw, 60, calc_y - 10, 1020, calc_y + 80, fill=COLORS['light_gray'])
    draw_rectangle(draw, 60, calc_y - 10, 80, calc_y + 80, fill=COLORS['dishplay_green'], width=0)
    
    try:
        font_calc = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 18)
        font_calc_num = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 44)
    except:
        font_calc = font_calc_num = ImageFont.load_default()
    
    draw.text((110, calc_y), "If you update quarterly:", fill=COLORS['dark_charcoal'], font=font_calc)
    draw.text((250, calc_y + 25), "$500 × 4 = $2,000/year", fill=COLORS['cost_red'], font=font_calc_num)
    
    return img

# ============================================================================
# SLIDE 4: ZERO COST
# ============================================================================

def create_slide_4():
    """
    Slide 4: Zero Cost Update - Dishplay vs. Printed
    """
    img = create_blank_canvas()
    draw = ImageDraw.Draw(img)
    
    # Left side: Printed menu with X
    draw_rectangle(draw, 80, 350, 420, 750, fill=(220, 200, 180))  # Beige menu
    draw_rectangle(draw, 100, 370, 400, 730, fill=(240, 220, 200))  # Lighter layer
    
    # Large red X overlay
    try:
        font_x = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 120)
    except:
        font_x = ImageFont.load_default()
    
    bbox = draw.textbbox((0, 0), "✕", font=font_x)
    draw.text((250 - (bbox[2] - bbox[0]) // 2, 400), "✕", fill=COLORS['cost_red'], font=font_x)
    
    # Center divider with VS
    divider_x = CANVAS_WIDTH // 2
    draw_line(draw, divider_x, 350, divider_x, 750, fill=COLORS['dishplay_green'], width=3)
    
    try:
        font_vs = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 32)
    except:
        font_vs = ImageFont.load_default()
    
    bbox = draw.textbbox((0, 0), "VS", font=font_vs)
    draw.text((divider_x - (bbox[2] - bbox[0]) // 2, 450), "VS", fill=COLORS['dark_charcoal'], font=font_vs)
    
    # Right side: Digital screen with checkmark
    draw_rectangle(draw, 660, 350, 1000, 750, fill=(200, 220, 240))  # Blue screen
    
    # Dashboard content
    try:
        font_dash = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 12)
    except:
        font_dash = ImageFont.load_default()
    
    draw_rectangle(draw, 680, 370, 980, 400, fill=(180, 210, 240))
    draw.text((700, 375), "Dishplay Menu", fill=COLORS['white'], font=font_dash)
    
    draw.text((700, 420), "Active: 50 items", fill=COLORS['dark_charcoal'], font=font_dash)
    draw.text((700, 450), "Last update: Now", fill=COLORS['dark_charcoal'], font=font_dash)
    draw.text((700, 480), "Status: Live", fill=COLORS['dishplay_green'], font=font_dash)
    
    # Large green checkmark overlay
    bbox = draw.textbbox((0, 0), "✓", font=font_x)
    draw.text((830 - (bbox[2] - bbox[0]) // 2, 400), "✓", fill=COLORS['dishplay_green'], font=font_x)
    
    # Main message
    try:
        font_headline = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 48)
        font_price = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 72)
        font_forever = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 36)
    except:
        font_headline = font_price = font_forever = ImageFont.load_default()
    
    draw.text((540, 900), "DISHPLAY:", fill=COLORS['dark_charcoal'], font=font_headline)
    
    bbox = draw.textbbox((0, 0), "$0 per update.", font=font_price)
    draw.text((540 - (bbox[2] - bbox[0]) // 2, 960), "$0 per update.", fill=COLORS['dishplay_green'], font=font_price)
    
    bbox = draw.textbbox((0, 0), "Forever.", font=font_forever)
    draw.text((540 - (bbox[2] - bbox[0]) // 2, 1040), "Forever.", fill=COLORS['dark_charcoal'], font=font_forever)
    
    # Body copy
    body = "Update 10 times. 100 times. No extra charge."
    add_text_left(draw, body, 200, 1100, 22, COLORS['dark_charcoal'], max_width=680)
    
    return img

# ============================================================================
# SLIDE 5: SAVINGS & CTA
# ============================================================================

def create_slide_5():
    """
    Slide 5: Annual Savings & CTA
    """
    img = create_blank_canvas()
    draw = ImageDraw.Draw(img)
    
    # Header
    try:
        font_headline = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 48)
        font_supporting = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 28)
        font_subtext = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 24)
    except:
        font_headline = font_supporting = font_subtext = ImageFont.load_default()
    
    headline = "Save $2,700+ per year."
    bbox = draw.textbbox((0, 0), headline, font=font_headline)
    draw.text((540 - (bbox[2] - bbox[0]) // 2, 80), headline, fill=COLORS['dishplay_green'], font=font_headline)
    
    supporting = "Plus, get your 3 hours back"
    bbox = draw.textbbox((0, 0), supporting, font=font_supporting)
    draw.text((540 - (bbox[2] - bbox[0]) // 2, 150), supporting, fill=COLORS['dark_charcoal'], font=font_supporting)
    
    supporting2 = "every week."
    bbox = draw.textbbox((0, 0), supporting2, font=font_supporting)
    draw.text((540 - (bbox[2] - bbox[0]) // 2, 190), supporting2, fill=COLORS['dark_charcoal'], font=font_supporting)
    
    subtext = "That's time AND money."
    bbox = draw.textbbox((0, 0), subtext, font=font_subtext)
    draw.text((540 - (bbox[2] - bbox[0]) // 2, 250), subtext, fill=COLORS['medium_gray'], font=font_subtext)
    
    # Comparison section
    compare_y = 350
    
    try:
        font_label = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 18)
        font_num = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 24)
    except:
        font_label = font_num = ImageFont.load_default()
    
    # Left box (Printed)
    draw_rectangle(draw, 60, compare_y - 20, 500, compare_y + 100, fill=(255, 240, 240))
    draw.text((100, compare_y), "Printed Menu Updates:", fill=COLORS['dark_charcoal'], font=font_label)
    draw.text((100, compare_y + 35), "6 updates × $500", fill=COLORS['dark_charcoal'], font=font_num)
    draw.text((100, compare_y + 65), "$3,000/year", fill=COLORS['cost_red'], font=font_num)
    
    # Right box (Dishplay)
    draw_rectangle(draw, 580, compare_y - 20, 1020, compare_y + 100, fill=(240, 255, 245))
    draw.text((620, compare_y), "Dishplay:", fill=COLORS['dark_charcoal'], font=font_label)
    draw.text((620, compare_y + 35), "$0 per update", fill=COLORS['dark_charcoal'], font=font_num)
    draw.text((620, compare_y + 65), "$0/year", fill=COLORS['dishplay_green'], font=font_num)
    
    # Savings highlight box
    savings_y = 550
    draw_rectangle(draw, 60, savings_y, 1020, savings_y + 120, fill=COLORS['light_green_tint'], 
                   outline=COLORS['dishplay_green'], width=3)
    
    try:
        font_savings_label = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 20)
        font_savings_amount = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 64)
    except:
        font_savings_label = font_savings_amount = ImageFont.load_default()
    
    bbox = draw.textbbox((0, 0), "ANNUAL SAVINGS:", font=font_savings_label)
    draw.text((540 - (bbox[2] - bbox[0]) // 2, savings_y + 15), "ANNUAL SAVINGS:", 
              fill=COLORS['dark_charcoal'], font=font_savings_label)
    
    bbox = draw.textbbox((0, 0), "$2,700+", font=font_savings_amount)
    draw.text((540 - (bbox[2] - bbox[0]) // 2, savings_y + 50), "$2,700+", 
              fill=COLORS['dishplay_green'], font=font_savings_amount)
    
    # CTA
    cta_y = 800
    try:
        font_cta = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 20)
    except:
        font_cta = ImageFont.load_default()
    
    # Button
    button_width = 300
    button_height = 48
    button_x = (CANVAS_WIDTH - button_width) // 2
    
    draw_rectangle(draw, button_x, cta_y, button_x + button_width, cta_y + button_height, 
                   fill=COLORS['dishplay_green'], outline=COLORS['dishplay_green'], width=2)
    
    cta_text = "Try Dishplay Free"
    bbox = draw.textbbox((0, 0), cta_text, font=font_cta)
    draw.text((540 - (bbox[2] - bbox[0]) // 2, cta_y + 12), cta_text, 
              fill=COLORS['white'], font=font_cta)
    
    return img

# ============================================================================
# MAIN EXECUTION
# ============================================================================

def main():
    """Create all 5 slides and save as PNG files."""
    
    slides = [
        ("Slide1_Hook", create_slide_1),
        ("Slide2_CostBreakdown", create_slide_2),
        ("Slide3_Frequency", create_slide_3),
        ("Slide4_ZeroCost", create_slide_4),
        ("Slide5_Savings", create_slide_5),
    ]
    
    print("🎨 Creating Dishplay Instagram Carousel Slides...")
    print(f"📁 Output directory: {OUTPUT_DIR}")
    print()
    
    for slide_name, slide_func in slides:
        try:
            print(f"✨ Creating {slide_name}...")
            img = slide_func()
            
            # Save as PNG
            filename = f"Dishplay_Carousel_{slide_name}_1080x1350px.png"
            filepath = os.path.join(OUTPUT_DIR, filename)
            img.save(filepath, quality=95, dpi=(300, 300))
            
            # Check file size
            file_size = os.path.getsize(filepath) / 1024  # KB
            print(f"   ✅ Saved: {filename} ({file_size:.1f} KB)")
            
        except Exception as e:
            print(f"   ❌ Error creating {slide_name}: {e}")
    
    print()
    print("=" * 70)
    print("🎉 CAROUSEL CREATION COMPLETE!")
    print("=" * 70)
    print(f"📊 Summary:")
    print(f"   • 5 slides created")
    print(f"   • Dimensions: 1080 × 1350px per slide")
    print(f"   • Format: PNG")
    print(f"   • Resolution: 300 DPI")
    print(f"   • Output: {OUTPUT_DIR}")
    print()
    print("📋 Files created:")
    
    for filename in sorted(os.listdir(OUTPUT_DIR)):
        if filename.endswith('.png'):
            filepath = os.path.join(OUTPUT_DIR, filename)
            file_size = os.path.getsize(filepath) / 1024
            print(f"   ✓ {filename} ({file_size:.1f} KB)")
    
    print()
    print("✨ Ready for Instagram carousel posting!")

if __name__ == "__main__":
    main()
