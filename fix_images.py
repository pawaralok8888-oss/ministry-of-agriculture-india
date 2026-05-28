import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

image_map = {
    'Rice (Paddy)': 'https://upload.wikimedia.org/wikipedia/commons/thumb/0/0a/20201102.Hengnan.Hybrid_rice_Sanyou-1.6.jpg/600px-20201102.Hengnan.Hybrid_rice_Sanyou-1.6.jpg',
    'Soybean': 'https://upload.wikimedia.org/wikipedia/commons/thumb/8/82/Soybean.USDA.jpg/600px-Soybean.USDA.jpg',
    'Groundnut': 'https://upload.wikimedia.org/wikipedia/commons/thumb/b/be/Peanuts.jpg/600px-Peanuts.jpg',
    'Mustard': 'https://upload.wikimedia.org/wikipedia/commons/thumb/9/9f/Mustard_field_in_Bangladesh_1.jpg/600px-Mustard_field_in_Bangladesh_1.jpg',
    'Gram (Chickpea)': 'https://upload.wikimedia.org/wikipedia/commons/thumb/8/89/Chickpea_BNC.jpg/600px-Chickpea_BNC.jpg',
    'Sugarcane': 'https://upload.wikimedia.org/wikipedia/commons/thumb/1/1a/Sugarcane_harvest.jpg/600px-Sugarcane_harvest.jpg',
    'Cotton': 'https://upload.wikimedia.org/wikipedia/commons/thumb/6/68/CottonPlant.JPG/600px-CottonPlant.JPG',
    'Tea': 'https://upload.wikimedia.org/wikipedia/commons/thumb/d/d3/Longjing_tea_steeping_in_gaiwan.jpg/600px-Longjing_tea_steeping_in_gaiwan.jpg',
    'Turmeric': 'https://upload.wikimedia.org/wikipedia/commons/thumb/a/ab/Turmeric_inflorescence.jpg/600px-Turmeric_inflorescence.jpg'
}

for crop, new_url in image_map.items():
    escaped_crop = re.escape(crop)
    # The current img tag pattern that has the old invalid unsplash url
    pattern = rf'<img src="https://images\.unsplash\.com/[^"]+" alt="{escaped_crop}" class="crop-icon"'
    replacement = f'<img src="{new_url}" alt="{crop}" class="crop-icon"'
    content = re.sub(pattern, replacement, content)
    
    # Also update the Javascript data so the modal opens with the real image
    js_pattern = rf"('{escaped_crop}': {{.*?img: ')(https://images\.unsplash\.com/[^']+)('.*?}})"
    content = re.sub(js_pattern, rf"\g<1>{new_url}\g<3>", content, flags=re.DOTALL)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Images replaced successfully.")
