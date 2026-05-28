import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

image_map = {
    'Rice (Paddy)': 'https://images.unsplash.com/photo-1586201375761-83865001e8ac?auto=format&fit=crop&w=600&q=80',
    'Maize (Corn)': 'https://images.unsplash.com/photo-1551754655-cd27e38d2076?auto=format&fit=crop&w=600&q=80',
    'Soybean': 'https://images.unsplash.com/photo-1596489370004-94bf80838634?auto=format&fit=crop&w=600&q=80',
    'Groundnut': 'https://images.unsplash.com/photo-1599815041047-9875fbaaeeb0?auto=format&fit=crop&w=600&q=80',
    'Wheat': 'https://images.unsplash.com/photo-1574323347407-f5e1ad6d020b?auto=format&fit=crop&w=600&q=80',
    'Mustard': 'https://images.unsplash.com/photo-1616781296627-7489ab59bfdf?auto=format&fit=crop&w=600&q=80',
    'Gram (Chickpea)': 'https://images.unsplash.com/photo-1515589656828-5683b5894178?auto=format&fit=crop&w=600&q=80',
    'Sugarcane': 'https://images.unsplash.com/photo-1591876527582-77742d4a1387?auto=format&fit=crop&w=600&q=80',
    'Cotton': 'https://images.unsplash.com/photo-1592484439078-4ea764a88031?auto=format&fit=crop&w=600&q=80',
    'Tea': 'https://images.unsplash.com/photo-1594921935639-6571be8222b4?auto=format&fit=crop&w=600&q=80',
    'Turmeric': 'https://images.unsplash.com/photo-1615486511484-92e172fc4fe0?auto=format&fit=crop&w=600&q=80',
    'Mango': 'https://images.unsplash.com/photo-1601493700631-2b16ec4b4716?auto=format&fit=crop&w=600&q=80'
}

# Update HTML card icons to real images with cover fit
for crop, img_url in image_map.items():
    escaped_crop = re.escape(crop)
    # The current img tag pattern
    pattern = rf'<img src="https://cdn-icons-png\.flaticon\.com[^"]+" alt="{escaped_crop}" class="crop-icon">'
    replacement = f'<img src="{img_url}" alt="{crop}" class="crop-icon" style="width:100%; height:100%; object-fit:cover; border-radius:12px 12px 0 0;">'
    content = re.sub(pattern, replacement, content)
    
    # Also update the Javascript data so the modal opens with the real image
    js_pattern = rf"('{escaped_crop}': {{.*?img: ')(https://cdn-icons-png\.flaticon\.com[^']+)('.*?}})"
    content = re.sub(js_pattern, rf"\g<1>{img_url}\g<3>", content, flags=re.DOTALL)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Images replaced successfully.")
