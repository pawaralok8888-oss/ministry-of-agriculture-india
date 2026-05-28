import os
import urllib.request
import re

os.makedirs('assets/crops', exist_ok=True)

downloads = {
    'Rice (Paddy)': ('https://upload.wikimedia.org/wikipedia/commons/0/0a/20201102.Hengnan.Hybrid_rice_Sanyou-1.6.jpg', 'rice.jpg'),
    'Soybean': ('https://upload.wikimedia.org/wikipedia/commons/8/82/Soybean.USDA.jpg', 'soybean.jpg'),
    'Groundnut': ('https://upload.wikimedia.org/wikipedia/commons/b/be/Peanuts.jpg', 'groundnut.jpg'),
    'Mustard': ('https://upload.wikimedia.org/wikipedia/commons/9/9f/Mustard_field_in_Bangladesh_1.jpg', 'mustard.jpg'),
    'Gram (Chickpea)': ('https://upload.wikimedia.org/wikipedia/commons/8/89/Chickpea_BNC.jpg', 'gram.jpg'),
    'Sugarcane': ('https://upload.wikimedia.org/wikipedia/commons/1/1a/Sugarcane_harvest.jpg', 'sugarcane.jpg'),
    'Cotton': ('https://upload.wikimedia.org/wikipedia/commons/6/68/CottonPlant.JPG', 'cotton.jpg'),
    'Tea': ('https://upload.wikimedia.org/wikipedia/commons/d/d3/Longjing_tea_steeping_in_gaiwan.jpg', 'tea.jpg'),
    'Turmeric': ('https://upload.wikimedia.org/wikipedia/commons/a/ab/Turmeric_inflorescence.jpg', 'turmeric.jpg'),
    
    'Maize (Corn)': ('https://images.unsplash.com/photo-1551754655-cd27e38d2076?auto=format&fit=crop&w=600&q=80', 'maize.jpg'),
    'Wheat': ('https://images.unsplash.com/photo-1574323347407-f5e1ad6d020b?auto=format&fit=crop&w=600&q=80', 'wheat.jpg'),
    'Mango': ('https://images.unsplash.com/photo-1601493700631-2b16ec4b4716?auto=format&fit=crop&w=600&q=80', 'mango.jpg')
}

opener = urllib.request.build_opener()
opener.addheaders = [('User-Agent', 'Mozilla/5.0')]
urllib.request.install_opener(opener)

for crop, (url, filename) in downloads.items():
    filepath = f'assets/crops/{filename}'
    if not os.path.exists(filepath):
        print(f'Downloading {crop}...')
        try:
            urllib.request.urlretrieve(url, filepath)
        except Exception as e:
            print(f'Error downloading {crop}: {e}')

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

for crop, (url, filename) in downloads.items():
    escaped_crop = re.escape(crop)
    # Update HTML cards
    pattern = rf'<img src="[^"]+" alt="{escaped_crop}" class="crop-icon"'
    replacement = f'<img src="assets/crops/{filename}" alt="{crop}" class="crop-icon"'
    content = re.sub(pattern, replacement, content)
    
    # Update JS object
    js_pattern = rf"('{escaped_crop}': {{.*?img: ')([^']+)(.*?}})"
    content = re.sub(js_pattern, rf"\g<1>assets/crops/{filename}\g<3>", content, flags=re.DOTALL)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print('All local image migrations complete.')
