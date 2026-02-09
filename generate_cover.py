from PIL import Image, ImageDraw, ImageFont
import os

def create_enhanced_cover():
    width = 2480
    height = 3508
    
    # Colors
    deep_blue = (20, 30, 48)      # Darker Navy
    royal_blue = (36, 59, 85)     # Gradient-like lighter blue
    accent_gold = (212, 175, 55)  # Gold accent
    white = (255, 255, 255)
    light_grey = (240, 240, 240)
    
    img = Image.new('RGB', (width, height), white)
    draw = ImageDraw.Draw(img)
    
    # --- GEOMETRIC BACKGROUND ---
    # Diagonal header split
    draw.polygon([(0, 0), (width, 0), (width, 1000), (0, 800)], fill=deep_blue)
    
    # Bottom geometric accent
    draw.polygon([(0, height-400), (width, height-200), (width, height), (0, height)], fill=deep_blue)
    draw.polygon([(0, height-380), (1000, height-250), (0, height)], fill=royal_blue)

    # Gold Line
    draw.line([(0, 800), (width, 1000)], fill=accent_gold, width=20)
    
    # Load Fonts
    try:
        font_univ = ImageFont.truetype("arialbd.ttf", 90)
        font_title = ImageFont.truetype("arialbd.ttf", 150)
        font_sub = ImageFont.truetype("arial.ttf", 80)
        font_names = ImageFont.truetype("arialbd.ttf", 75)
        font_label = ImageFont.truetype("arial.ttf", 60)
    except:
        font_univ = ImageFont.load_default()
        font_title = ImageFont.load_default()
        font_sub = ImageFont.load_default()
        font_names = ImageFont.load_default()
        font_label = ImageFont.load_default()

    # --- HEADER TEXT ---
    draw.text((100, 100), "UNIVERSITÉ SULTAN MOULAY SLIMANE", font=font_univ, fill=white)
    draw.text((100, 220), "Faculté des Sciences et Techniques", font=font_sub, fill=(200, 200, 200))
    
    # --- MOCKUP PLACEMENT ---
    # We will try to load the generated mockups. If not found, draw placeholders.
    mockup_files = [
        "c:/Users/hp/.gemini/antigravity/brain/8a89d4c2-318b-470b-98b5-25dcc183e359/mockup_dashboard_cfc_1770165727187.png", # Update with actual recent paths or filename logic
        "c:/Users/hp/.gemini/antigravity/brain/8a89d4c2-318b-470b-98b5-25dcc183e359/mockup_catalogue_cfc_1770165727187.png"
    ]
    
    # Fallback to search in brain dir if exact names vary
    brain_dir = "c:/Users/hp/.gemini/antigravity/brain/8a89d4c2-318b-470b-98b5-25dcc183e359/"
    found_images = [os.path.join(brain_dir, f) for f in os.listdir(brain_dir) if f.endswith(".png") and "mockup" in f]
    
    # Use found images or placeholders
    images_to_paste = found_images[:2]
    
    y_pos = 1100
    x_offset = 150
    
    if images_to_paste:
        for i, img_path in enumerate(images_to_paste):
            try:
                # Resize and paste with border
                screenshot = Image.open(img_path)
                screenshot = screenshot.resize((1000, 600))
                
                # Add border
                border = 20
                bg_rect = Image.new('RGB', (1000 + 2*border, 600 + 2*border), white)
                bg_rect.paste(screenshot, (border, border))
                
                # Paste onto canvas (staggered)
                paste_x = x_offset + (i * 1050)
                paste_y = y_pos + (i * 300)
                
                img.paste(bg_rect, (paste_x, paste_y))
                
            except Exception as e:
                print(f"Error loading {img_path}: {e}")
                draw.rectangle([(x_offset + i*1000, y_pos), (x_offset + i*1000 + 900, y_pos+500)], fill=(200, 200, 200), outline=deep_blue)
                draw.text((x_offset + i*1000 + 100, y_pos+200), "Mockup Interface", font=font_sub, fill=deep_blue)
    else:
        # Drawing placeholders if no images found
         draw.rectangle([(200, 1200), (1100, 1800)], fill=light_grey, outline=deep_blue)
         draw.text((400, 1450), "Dashboard UI", font=font_names, fill=deep_blue)
         
         draw.rectangle([(1300, 1500), (2200, 2100)], fill=light_grey, outline=deep_blue)
         draw.text((1500, 1750), "Catalogue UI", font=font_names, fill=deep_blue)

    # --- TITLE ---
    # Overlaying title potentially over images or empty space
    # Let's put title below images or to the side? The design requested "add designs and screens".
    # Putting title very large in the middle/bottom might be better.
    
    text_y = 2300
    draw.text((150, text_y), "RAPPORT DE FIN D'ÉTUDES", font=font_title, fill=deep_blue)
    draw.text((150, text_y + 180), "CFC MANAGEMENT SYSTEM", font=font_univ, fill=royal_blue)
    
    # --- FOOTER INFO ---
    info_y = 2800
    
    # Box for students
    draw.rectangle([(100, info_y), (1000, info_y + 400)], outline=deep_blue, width=5)
    draw.text((150, info_y + 30), "RÉALISÉ PAR :", font=font_label, fill=royal_blue)
    draw.text((150, info_y + 120), "Khadija RIJIA", font=font_names, fill=deep_blue)
    draw.text((150, info_y + 220), "Fatima Zahra OUBELHAJ", font=font_names, fill=deep_blue)
    
    # Box for Prof
    draw.rectangle([(1400, info_y), (2300, info_y + 400)], fill=deep_blue)
    draw.text((1450, info_y + 30), "ENCADRÉ PAR :", font=font_label, fill=white)
    draw.text((1450, info_y + 150), "Mr. Mohamed BINIZ", font=font_names, fill=white)

    # Module
    draw.text((150, 2600), "Module : Modélisation UML & Génie Logiciel", font=font_sub, fill=accent_gold)

    # Save
    if not os.path.exists('screenshots'):
        os.makedirs('screenshots')
    img.save("screenshots/PAGE_DE_GARDE_DESIGN_V2.png")
    print("Design V2 saved.")

if __name__ == "__main__":
    create_enhanced_cover()
