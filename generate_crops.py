import json

html = '''
        <!-- Crops Encyclopedia Section -->
        <style>
            .crop-filters .filter-btn {
                background: white; border: none; padding: 10px 20px; border-radius: 25px; font-weight: bold; color: #555; cursor: pointer; box-shadow: 0 2px 5px rgba(0,0,0,0.1); transition: all 0.3s;
            }
            .crop-filters .filter-btn.active, .crop-filters .filter-btn:hover {
                background: var(--primary-color); color: white;
            }
            .crop-card {
                background: white; border-radius: 12px; overflow: hidden; box-shadow: 0 4px 10px rgba(0,0,0,0.08); transition: all 0.3s; display: flex; flex-direction: column; cursor: pointer;
            }
            .crop-card:hover {
                transform: translateY(-5px); box-shadow: 0 8px 15px rgba(0,0,0,0.15);
            }
            .crop-img-container {
                height: 140px; display: flex; align-items: center; justify-content: center; padding: 20px;
            }
            .crop-icon { width: 80px; height: 80px; object-fit: contain; }
            .crop-info { padding: 20px; flex-grow: 1; display: flex; flex-direction: column; }
            .crop-title { font-size: 1.2rem; margin-bottom: 10px; color: #333; line-height: 1.3; }
            .crop-tag { display: inline-block; padding: 4px 10px; border-radius: 4px; font-size: 0.75rem; font-weight: bold; margin-bottom: 15px; width: fit-content; }
            .tag-kharif { background: #ffebd6; color: #e67e22; }
            .tag-rabi { background: #e0f2f1; color: #00897b; }
            .tag-cash { background: #f1f8e9; color: #558b2f; }
            .tag-spices { background: #fbe9e7; color: #d84315; }
            .tag-horti { background: #fce4ec; color: #c2185b; }
            .crop-states { color: #666; font-size: 0.9rem; margin-bottom: 20px; flex-grow: 1; }
            .crop-footer { display: flex; justify-content: space-between; align-items: center; border-top: 1px solid #eee; padding-top: 15px; }
            .crop-type { font-size: 0.8rem; font-weight: bold; color: #999; letter-spacing: 1px; }
            .crop-details { color: var(--primary-color); font-weight: bold; font-size: 0.9rem; }
        </style>
        <section class="section-padding" style="background-color: #f4fbf4;">
            <div class="container">
                <div style="text-align: center; margin-bottom: 40px;">
                    <p style="color: var(--secondary-color); font-weight: bold; text-transform: uppercase; letter-spacing: 2px; margin-bottom: 10px;" data-i18n="crops_subtitle">— Crop Encyclopedia —</p>
                    <h2 style="font-size: 2.8rem; color: var(--accent-color); margin-bottom: 15px;" data-i18n="crops_title">Crops of India — Complete Guide</h2>
                    <p style="color: #555; font-size: 1.1rem; max-width: 700px; margin: 0 auto;" data-i18n="crops_desc">Explore India's rich agricultural heritage — from Kharif and Rabi to spices and cash crops. Click any crop to view detailed information.</p>
                </div>

                <!-- Filters -->
                <div class="crop-filters" style="display: flex; flex-wrap: wrap; justify-content: center; gap: 15px; margin-bottom: 40px;">
                    <button class="filter-btn active" onclick="filterCrops('all')">🌾 ALL CROPS</button>
                    <button class="filter-btn" onclick="filterCrops('kharif')">🌻 KHARIF</button>
                    <button class="filter-btn" onclick="filterCrops('rabi')">❄️ RABI</button>
                    <button class="filter-btn" onclick="filterCrops('cash-crop')">💰 CASH CROPS</button>
                    <button class="filter-btn" onclick="filterCrops('spices')">🌶️ SPICES</button>
                    <button class="filter-btn" onclick="filterCrops('horticulture')">🍎 HORTICULTURE</button>
                </div>

                <!-- Grid -->
                <div class="crops-grid" style="display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 25px;">
'''

crops = [
    {'name': 'Rice (Paddy)', 'hi': 'चावल / धान', 'cat': 'kharif', 'tag_class': 'tag-kharif', 'tag_text': 'KHARIF', 'states': 'West Bengal, Uttar Pradesh, Punjab, Andhra Pradesh', 'type': 'CEREAL', 'img': 'https://cdn-icons-png.flaticon.com/512/3014/3014411.png', 'bg': '#fce4ce'},
    {'name': 'Maize (Corn)', 'hi': 'मक्का', 'cat': 'kharif', 'tag_class': 'tag-kharif', 'tag_text': 'KHARIF', 'states': 'Madhya Pradesh, Karnataka, Maharashtra', 'type': 'CEREAL', 'img': 'https://cdn-icons-png.flaticon.com/512/1147/1147814.png', 'bg': '#fdf0c3'},
    {'name': 'Soybean', 'hi': 'सोयाबीन', 'cat': 'kharif', 'tag_class': 'tag-kharif', 'tag_text': 'KHARIF', 'states': 'Madhya Pradesh, Maharashtra, Rajasthan', 'type': 'OILSEED / PULSE', 'img': 'https://cdn-icons-png.flaticon.com/512/6122/6122115.png', 'bg': '#f3e5f5'},
    {'name': 'Groundnut', 'hi': 'मूंगफली', 'cat': 'kharif', 'tag_class': 'tag-kharif', 'tag_text': 'KHARIF', 'states': 'Gujarat, Rajasthan, Andhra Pradesh', 'type': 'OILSEED', 'img': 'https://cdn-icons-png.flaticon.com/512/3233/3233630.png', 'bg': '#e8f5e9'},
    
    {'name': 'Wheat', 'hi': 'गेहूँ', 'cat': 'rabi', 'tag_class': 'tag-rabi', 'tag_text': 'RABI', 'states': 'Uttar Pradesh, Madhya Pradesh, Punjab', 'type': 'CEREAL', 'img': 'https://cdn-icons-png.flaticon.com/512/2821/2821817.png', 'bg': '#e3f2fd'},
    {'name': 'Mustard', 'hi': 'सरसों', 'cat': 'rabi', 'tag_class': 'tag-rabi', 'tag_text': 'RABI', 'states': 'Rajasthan, Madhya Pradesh, Haryana', 'type': 'OILSEED', 'img': 'https://cdn-icons-png.flaticon.com/512/3024/3024523.png', 'bg': '#fff8e1'},
    {'name': 'Gram (Chickpea)', 'hi': 'चना', 'cat': 'rabi', 'tag_class': 'tag-rabi', 'tag_text': 'RABI', 'states': 'Madhya Pradesh, Rajasthan, Maharashtra', 'type': 'PULSE', 'img': 'https://cdn-icons-png.flaticon.com/512/7504/7504246.png', 'bg': '#fbe9e7'},
    
    {'name': 'Sugarcane', 'hi': 'गन्ना', 'cat': 'cash-crop', 'tag_class': 'tag-cash', 'tag_text': 'CASH CROP', 'states': 'Uttar Pradesh, Maharashtra, Karnataka', 'type': 'CASH CROP', 'img': 'https://cdn-icons-png.flaticon.com/512/2079/2079361.png', 'bg': '#e8f5e9'},
    {'name': 'Cotton', 'hi': 'कपास', 'cat': 'cash-crop', 'tag_class': 'tag-cash', 'tag_text': 'CASH CROP', 'states': 'Gujarat, Maharashtra, Telangana', 'type': 'FIBER', 'img': 'https://cdn-icons-png.flaticon.com/512/1792/1792942.png', 'bg': '#ede7f6'},
    {'name': 'Tea', 'hi': 'चाय', 'cat': 'cash-crop', 'tag_class': 'tag-cash', 'tag_text': 'CASH CROP', 'states': 'Assam, West Bengal, Tamil Nadu', 'type': 'PLANTATION', 'img': 'https://cdn-icons-png.flaticon.com/512/3014/3014529.png', 'bg': '#e0f2f1'},
    
    {'name': 'Turmeric', 'hi': 'हल्दी', 'cat': 'spices', 'tag_class': 'tag-spices', 'tag_text': 'SPICES', 'states': 'Telangana, Maharashtra, Tamil Nadu', 'type': 'SPICE', 'img': 'https://cdn-icons-png.flaticon.com/512/7667/7667954.png', 'bg': '#fff3e0'},
    {'name': 'Mango', 'hi': 'आम', 'cat': 'horticulture', 'tag_class': 'tag-horti', 'tag_text': 'HORTICULTURE', 'states': 'Uttar Pradesh, Andhra Pradesh, Karnataka', 'type': 'FRUIT', 'img': 'https://cdn-icons-png.flaticon.com/512/2881/2881206.png', 'bg': '#fffde7'},
]

for c in crops:
    html += f'''
                    <div class="crop-card" data-category="{c['cat']}" onclick="alert('More details about {c['name']} ({c['type']}) grown in {c['states']} will be shown here.')">
                        <div class="crop-img-container" style="background-color: {c['bg']};">
                            <img src="{c['img']}" alt="{c['name']}" class="crop-icon">
                        </div>
                        <div class="crop-info">
                            <h3 class="crop-title">{c['name']} <br><small style="color:#777; font-weight:normal; font-size:0.9rem;">{c['hi']}</small></h3>
                            <span class="crop-tag {c['tag_class']}">{c['tag_text']}</span>
                            <p class="crop-states"><i class="fas fa-map-marker-alt" style="color:#e74c3c;"></i> {c['states']}</p>
                            <div class="crop-footer">
                                <span class="crop-type">{c['type']}</span>
                                <span class="crop-details">Details &rarr;</span>
                            </div>
                        </div>
                    </div>
'''

html += '''
                </div>
            </div>
        </section>

        <script>
            function filterCrops(cat) {
                // Update buttons
                document.querySelectorAll('.crop-filters .filter-btn').forEach(btn => btn.classList.remove('active'));
                event.target.classList.add('active');

                // Filter cards
                const cards = document.querySelectorAll('.crop-card');
                cards.forEach(card => {
                    if(cat === 'all' || card.getAttribute('data-category') === cat) {
                        card.style.display = 'flex';
                    } else {
                        card.style.display = 'none';
                    }
                });
            }
        </script>
'''

with open('crops_section.html', 'w', encoding='utf-8') as f:
    f.write(html)
