import json
import re

modal_css = '''
<style>
/* Crop Modal Styles */
.crop-modal-overlay {
    display: none; position: fixed; top: 0; left: 0; width: 100%; height: 100%;
    background-color: rgba(0, 0, 0, 0.7); z-index: 2000; overflow-y: auto;
    padding: 20px; align-items: flex-start; justify-content: center; backdrop-filter: blur(5px);
}
.crop-modal-content {
    background-color: #fff; margin: 40px auto; border-radius: 12px; width: 100%; max-width: 800px;
    position: relative; overflow: hidden; box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.5);
    animation: modalFadeIn 0.3s ease-out;
}
@keyframes modalFadeIn {
    from { opacity: 0; transform: translateY(-20px); }
    to { opacity: 1; transform: translateY(0); }
}
.crop-modal-header {
    height: 180px; display: flex; align-items: center; justify-content: center; position: relative;
}
.crop-modal-icon { width: 100px; height: 100px; object-fit: contain; }
.crop-modal-close {
    position: absolute; top: 15px; right: 15px; color: #fff; background: rgba(0,0,0,0.2);
    width: 30px; height: 30px; border-radius: 50%; display: flex; align-items: center; justify-content: center;
    font-size: 20px; cursor: pointer; transition: background 0.2s;
}
.crop-modal-close:hover { background: rgba(0,0,0,0.4); }
.crop-modal-body { padding: 30px; }
.modal-hi-name { color: #666; font-size: 1rem; margin-bottom: 5px; }
.modal-en-name { font-size: 2.2rem; color: #222; margin-bottom: 5px; font-family: 'Merriweather', serif; }
.modal-sci-name { color: #888; font-style: italic; margin-bottom: 20px; }
.modal-tags { display: flex; gap: 10px; margin-bottom: 25px; }
.modal-tag { padding: 5px 12px; border-radius: 20px; font-size: 0.8rem; font-weight: bold; background: #f0f0f0; color: #555; }
.modal-tag-season { background: #fff3e0; color: #e65100; }
.modal-tag-type { background: #f5f5f5; color: #424242; }
.modal-description {
    background: #f4fbfa; border-left: 4px solid #27ae60; padding: 15px 20px; margin-bottom: 30px;
    color: #444; line-height: 1.6; border-radius: 0 8px 8px 0;
}
.modal-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 15px; margin-bottom: 30px; }
.modal-info-card { background: #fdfaf6; border: 1px solid #f0e6d2; padding: 15px; border-radius: 8px; }
.modal-info-card h4 { font-size: 0.85rem; color: #7f8c8d; text-transform: uppercase; margin-bottom: 8px; display: flex; align-items: center; gap: 8px; }
.modal-info-card p { color: #2c3e50; font-weight: 500; margin: 0; }
.modal-section { margin-bottom: 30px; }
.modal-section h4 { font-size: 0.9rem; color: #7f8c8d; text-transform: uppercase; margin-bottom: 15px; display: flex; align-items: center; gap: 8px; }
.states-section { background: #e8f5e9; padding: 20px; border-radius: 8px; }
.states-tags, .uses-tags { display: flex; flex-wrap: wrap; gap: 10px; }
.state-tag { background: #fff; padding: 6px 15px; border-radius: 20px; font-size: 0.9rem; color: #2e7d32; border: 1px solid #c8e6c9; }
.state-tag.top-state { background: #2e7d32; color: #fff; font-weight: bold; }
.use-tag { background: #fff8e1; border: 1px solid #ffecb3; padding: 6px 15px; border-radius: 20px; font-size: 0.9rem; color: #8d6e63; }
</style>
'''

modal_html = '''
<!-- Crop Detail Modal -->
<div id="cropModal" class="crop-modal-overlay" onclick="if(event.target===this) closeModal()">
    <div class="crop-modal-content">
        <div class="crop-modal-header" id="modalHeader" style="background: #e67e22;">
            <span class="crop-modal-close" onclick="closeModal()">&times;</span>
            <img src="" id="modalIcon" class="crop-modal-icon">
        </div>
        <div class="crop-modal-body">
            <p id="modalHiName" class="modal-hi-name"></p>
            <h2 id="modalEnName" class="modal-en-name"></h2>
            <p id="modalSciName" class="modal-sci-name"></p>
            
            <div class="modal-tags">
                <span id="modalSeasonTag" class="modal-tag modal-tag-season"></span>
                <span id="modalTypeTag" class="modal-tag modal-tag-type"></span>
            </div>
            
            <div class="modal-description" id="modalDesc"></div>
            
            <div class="modal-grid">
                <div class="modal-info-card">
                    <h4>🌱 SOWING PERIOD</h4>
                    <p id="modalSowing"></p>
                </div>
                <div class="modal-info-card">
                    <h4>🌾 HARVESTING PERIOD</h4>
                    <p id="modalHarvesting"></p>
                </div>
                <div class="modal-info-card">
                    <h4>🌡️ TEMPERATURE</h4>
                    <p id="modalTemp"></p>
                </div>
                <div class="modal-info-card">
                    <h4>🌧️ RAINFALL REQUIRED</h4>
                    <p id="modalRainfall"></p>
                </div>
                <div class="modal-info-card">
                    <h4>💧 WATER REQUIREMENT</h4>
                    <p id="modalWater"></p>
                </div>
                <div class="modal-info-card">
                    <h4>⛰️ SOIL TYPE</h4>
                    <p id="modalSoil"></p>
                </div>
            </div>
            
            <div class="modal-section states-section">
                <h4>🗺️ GROWING STATES IN INDIA</h4>
                <div class="states-tags" id="modalStates"></div>
            </div>
            
            <div class="modal-section uses-section">
                <h4>🔧 USES &amp; APPLICATIONS</h4>
                <div class="uses-tags" id="modalUses"></div>
            </div>
        </div>
    </div>
</div>
'''

crop_data_script = '''
<script>
const cropDetailsData = {
    'Rice (Paddy)': {
        enName: 'Rice (Paddy)', hiName: 'चावल / धान', sciName: 'Scientific name: Oryza sativa', season: 'KHARIF CROP', type: 'CEREAL', bg: '#e67e22', img: 'https://cdn-icons-png.flaticon.com/512/3014/3014411.png',
        desc: 'Rice is the staple food crop of India and the second-largest produced cereal in the world. It thrives in warm, humid conditions with abundant water supply. India is the world\\'s second-largest producer and one of the top exporters of rice, particularly Basmati varieties.',
        sowing: 'June – July (Kharif)', harvesting: 'October – November', temp: '20–35°C', rainfall: '100–200 cm', water: 'High (flood irrigation or SRI method)', soil: 'Clayey loam, alluvial',
        topStates: ['West Bengal', 'Uttar Pradesh', 'Punjab', 'Andhra Pradesh'], otherStates: ['Tamil Nadu', 'Odisha', 'Bihar', 'Chhattisgarh', 'Assam', 'Telangana', 'Jharkhand', 'Kerala', 'Haryana', 'Karnataka', 'Maharashtra'],
        uses: ['Food (cooked rice, poha, idli, dosa)', 'Rice bran oil', 'Animal feed', 'Straw for thatching', 'Biogas production', 'Fermented products']
    },
    'Maize (Corn)': {
        enName: 'Maize (Corn)', hiName: 'मक्का', sciName: 'Scientific name: Zea mays', season: 'KHARIF CROP', type: 'CEREAL', bg: '#f1c40f', img: 'https://cdn-icons-png.flaticon.com/512/1147/1147814.png',
        desc: 'Maize is a versatile crop grown globally, serving as food for humans and feed for animals. It is known as the "Queen of Cereals" due to its highest genetic yield potential among cereals.',
        sowing: 'June – July (Kharif)', harvesting: 'September – October', temp: '21–27°C', rainfall: '50–100 cm', water: 'Moderate', soil: 'Well-drained alluvial or loamy soil',
        topStates: ['Madhya Pradesh', 'Karnataka', 'Maharashtra', 'Rajasthan'], otherStates: ['Uttar Pradesh', 'Bihar', 'Andhra Pradesh', 'Telangana'],
        uses: ['Corn flour', 'Poultry & animal feed', 'Sweet corn', 'Bioethanol', 'Corn syrup']
    },
    'Soybean': {
        enName: 'Soybean', hiName: 'सोयाबीन', sciName: 'Scientific name: Glycine max', season: 'KHARIF CROP', type: 'OILSEED / PULSE', bg: '#9b59b6', img: 'https://cdn-icons-png.flaticon.com/512/6122/6122115.png',
        desc: 'Soybean is a globally important crop providing both protein-rich food and oil. It is highly valued for its role in improving soil fertility through nitrogen fixation.',
        sowing: 'June – July', harvesting: 'September – October', temp: '25–30°C', rainfall: '60–65 cm', water: 'Moderate', soil: 'Well-drained loamy soil',
        topStates: ['Madhya Pradesh', 'Maharashtra', 'Rajasthan'], otherStates: ['Karnataka', 'Telangana', 'Chhattisgarh'],
        uses: ['Edible oil', 'Soy milk, Tofu', 'Animal feed (Soy meal)', 'Industrial lubricants', 'Biodiesel']
    },
    'Groundnut': {
        enName: 'Groundnut', hiName: 'मूंगफली', sciName: 'Scientific name: Arachis hypogaea', season: 'KHARIF CROP', type: 'OILSEED', bg: '#2ecc71', img: 'https://cdn-icons-png.flaticon.com/512/3233/3233630.png',
        desc: 'Groundnut is a major oilseed crop in India. It is a legume crop grown mainly for its edible seeds, which are rich in protein and oil.',
        sowing: 'June – July', harvesting: 'October – November', temp: '20–30°C', rainfall: '50–75 cm', water: 'Moderate (drought tolerant once established)', soil: 'Sandy loam or well-drained loamy soil',
        topStates: ['Gujarat', 'Rajasthan', 'Andhra Pradesh', 'Tamil Nadu'], otherStates: ['Karnataka', 'Maharashtra', 'Madhya Pradesh'],
        uses: ['Edible oil', 'Roasted peanuts', 'Peanut butter', 'Animal feed (oil cake)', 'Confectionery']
    },
    'Wheat': {
        enName: 'Wheat', hiName: 'गेहूँ', sciName: 'Scientific name: Triticum aestivum', season: 'RABI CROP', type: 'CEREAL', bg: '#3498db', img: 'https://cdn-icons-png.flaticon.com/512/2821/2821817.png',
        desc: 'Wheat is the second most important cereal crop in India after rice, playing a vital role in the food security of northern and north-western India.',
        sowing: 'October – November', harvesting: 'March – April', temp: '10–15°C (sowing), 21-26°C (harvesting)', rainfall: '50–75 cm', water: 'Moderate', soil: 'Well-drained fertile loamy and clayey loam',
        topStates: ['Uttar Pradesh', 'Madhya Pradesh', 'Punjab', 'Haryana'], otherStates: ['Rajasthan', 'Bihar', 'Gujarat'],
        uses: ['Flour (Atta) for chapati', 'Bakery products', 'Semolina (Suji)', 'Animal feed']
    },
    'Mustard': {
        enName: 'Mustard', hiName: 'सरसों', sciName: 'Scientific name: Brassica juncea', season: 'RABI CROP', type: 'OILSEED', bg: '#f1c40f', img: 'https://cdn-icons-png.flaticon.com/512/3024/3024523.png',
        desc: 'Mustard is a prominent rabi oilseed crop widely cultivated in northern India. It is valued for its pungent oil used in cooking and pickles.',
        sowing: 'September – October', harvesting: 'February – March', temp: '15–25°C', rainfall: '25–40 cm', water: 'Low (drought tolerant)', soil: 'Sandy loam to clay loam',
        topStates: ['Rajasthan', 'Madhya Pradesh', 'Haryana', 'Uttar Pradesh'], otherStates: ['West Bengal', 'Gujarat', 'Assam'],
        uses: ['Mustard oil for cooking', 'Condiment/Spice', 'Animal feed (oil cake)', 'Green manure']
    },
    'Gram (Chickpea)': {
        enName: 'Gram (Chickpea)', hiName: 'चना', sciName: 'Scientific name: Cicer arietinum', season: 'RABI CROP', type: 'PULSE', bg: '#e74c3c', img: 'https://cdn-icons-png.flaticon.com/512/7504/7504246.png',
        desc: 'Gram, or chickpea, is the most vital pulse crop of India, rich in protein and fiber. It helps in restoring soil fertility by fixing atmospheric nitrogen.',
        sowing: 'October – November', harvesting: 'March – April', temp: '20–25°C', rainfall: '40–50 cm', water: 'Low', soil: 'Well-drained heavy soils, clay loam',
        topStates: ['Madhya Pradesh', 'Rajasthan', 'Maharashtra', 'Uttar Pradesh'], otherStates: ['Karnataka', 'Andhra Pradesh', 'Gujarat'],
        uses: ['Dal', 'Besan (Gram flour)', 'Roasted snacks', 'Animal feed']
    },
    'Sugarcane': {
        enName: 'Sugarcane', hiName: 'गन्ना', sciName: 'Scientific name: Saccharum officinarum', season: 'CASH CROP', type: 'CASH CROP', bg: '#2ecc71', img: 'https://cdn-icons-png.flaticon.com/512/2079/2079361.png',
        desc: 'Sugarcane is a long-duration cash crop and the main source of sugar, gur, and khandsari in India. It requires a hot and humid climate.',
        sowing: 'January – March', harvesting: 'December – March', temp: '21–27°C', rainfall: '75–150 cm', water: 'Very High', soil: 'Deep rich loamy soil',
        topStates: ['Uttar Pradesh', 'Maharashtra', 'Karnataka', 'Tamil Nadu'], otherStates: ['Bihar', 'Gujarat', 'Haryana'],
        uses: ['Sugar', 'Jaggery (Gur)', 'Ethanol production', 'Bagasse (paper/power)', 'Molasses']
    },
    'Cotton': {
        enName: 'Cotton', hiName: 'कपास', sciName: 'Scientific name: Gossypium spp.', season: 'CASH CROP', type: 'FIBER', bg: '#95a5a6', img: 'https://cdn-icons-png.flaticon.com/512/1792/1792942.png',
        desc: 'Cotton is the most important fiber crop in India, acting as the backbone of the country\\'s textile industry. It requires frost-free days and abundant sunshine.',
        sowing: 'April – June (varies by region)', harvesting: 'October – January', temp: '21–30°C', rainfall: '50–100 cm', water: 'Moderate', soil: 'Black cotton soil (Regur)',
        topStates: ['Gujarat', 'Maharashtra', 'Telangana', 'Andhra Pradesh'], otherStates: ['Madhya Pradesh', 'Haryana', 'Punjab'],
        uses: ['Textile and clothing', 'Cottonseed oil', 'Animal feed (cottonseed cake)', 'Medical supplies']
    },
    'Tea': {
        enName: 'Tea', hiName: 'चाय', sciName: 'Scientific name: Camellia sinensis', season: 'CASH CROP', type: 'PLANTATION', bg: '#1abc9c', img: 'https://cdn-icons-png.flaticon.com/512/3014/3014529.png',
        desc: 'Tea is a vital plantation crop and beverage in India, primarily grown on hill slopes with well-drained soils to prevent waterlogging around roots.',
        sowing: 'Transplanted as saplings', harvesting: 'Plucked continuously (March - November)', temp: '20–30°C', rainfall: '150–300 cm', water: 'High but requires good drainage', soil: 'Deep, fertile, well-drained soil rich in humus',
        topStates: ['Assam', 'West Bengal', 'Tamil Nadu', 'Kerala'], otherStates: ['Tripura', 'Arunachal Pradesh', 'Himachal Pradesh'],
        uses: ['Beverage', 'Flavoring agent', 'Extracts for cosmetics']
    },
    'Turmeric': {
        enName: 'Turmeric', hiName: 'हल्दी', sciName: 'Scientific name: Curcuma longa', season: 'SPICES', type: 'SPICE', bg: '#f39c12', img: 'https://cdn-icons-png.flaticon.com/512/7667/7667954.png',
        desc: 'Turmeric is a major spice crop with widespread culinary and medicinal uses. India is the largest producer, consumer, and exporter of turmeric.',
        sowing: 'May – June', harvesting: 'January – March', temp: '20–30°C', rainfall: '150–250 cm', water: 'High', soil: 'Well-drained sandy or clay loam',
        topStates: ['Telangana', 'Maharashtra', 'Tamil Nadu', 'Andhra Pradesh'], otherStates: ['Odisha', 'Karnataka', 'West Bengal'],
        uses: ['Spice & food coloring', 'Traditional medicine (Ayurveda)', 'Cosmetics', 'Dyes']
    },
    'Mango': {
        enName: 'Mango', hiName: 'आम', sciName: 'Scientific name: Mangifera indica', season: 'HORTICULTURE', type: 'FRUIT', bg: '#f1c40f', img: 'https://cdn-icons-png.flaticon.com/512/2881/2881206.png',
        desc: 'Mango is the national fruit of India, renowned for its taste and variety. India is the world\\'s leading producer of mangoes.',
        sowing: 'Planted as grafts', harvesting: 'April – July', temp: '24–27°C', rainfall: '75–250 cm', water: 'Moderate', soil: 'Deep, well-drained lateritic or alluvial soil',
        topStates: ['Uttar Pradesh', 'Andhra Pradesh', 'Karnataka', 'Bihar'], otherStates: ['Gujarat', 'Maharashtra', 'Tamil Nadu'],
        uses: ['Fresh fruit consumption', 'Pickles and chutneys', 'Juices and pulps', 'Jams and jellies']
    }
};

function openModal(cropKey) {
    const data = cropDetailsData[cropKey];
    if (!data) return;

    document.getElementById('modalHeader').style.backgroundColor = data.bg;
    document.getElementById('modalIcon').src = data.img;
    document.getElementById('modalHiName').textContent = data.hiName;
    document.getElementById('modalEnName').textContent = data.enName;
    document.getElementById('modalSciName').textContent = data.sciName;
    
    document.getElementById('modalSeasonTag').textContent = data.season;
    document.getElementById('modalTypeTag').textContent = data.type;
    document.getElementById('modalDesc').textContent = data.desc;
    
    document.getElementById('modalSowing').textContent = data.sowing;
    document.getElementById('modalHarvesting').textContent = data.harvesting;
    document.getElementById('modalTemp').textContent = data.temp;
    document.getElementById('modalRainfall').textContent = data.rainfall;
    document.getElementById('modalWater').textContent = data.water;
    document.getElementById('modalSoil').textContent = data.soil;
    
    // States
    const statesContainer = document.getElementById('modalStates');
    statesContainer.innerHTML = '';
    data.topStates.forEach(state => {
        statesContainer.innerHTML += `<span class="state-tag top-state">⭐ ${state}</span>`;
    });
    data.otherStates.forEach(state => {
        statesContainer.innerHTML += `<span class="state-tag">${state}</span>`;
    });
    
    // Uses
    const usesContainer = document.getElementById('modalUses');
    usesContainer.innerHTML = '';
    data.uses.forEach(use => {
        usesContainer.innerHTML += `<span class="use-tag">${use}</span>`;
    });

    const modal = document.getElementById('cropModal');
    modal.style.display = 'flex';
    document.body.style.overflow = 'hidden'; // Prevent scrolling
}

function closeModal() {
    document.getElementById('cropModal').style.display = 'none';
    document.body.style.overflow = '';
}
</script>
'''

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

content = re.sub(r'onclick="alert\(\'More details about ([^\(]+(?: \([^\)]+\))?) \([A-Z /]+\) grown in [^\']+\'\)"', r'onclick="openModal(\'\1\')"', content)

for c in ['Rice (Paddy)', 'Maize (Corn)', 'Soybean', 'Groundnut', 'Wheat', 'Mustard', 'Gram (Chickpea)', 'Sugarcane', 'Cotton', 'Tea', 'Turmeric', 'Mango']:
    content = re.sub(f'onclick="alert[^"]*{c}[^"]*"', f'onclick="openModal(\'{c}\')"', content)

injection = modal_css + modal_html + crop_data_script + '\\n</body>'
content = content.replace('</body>', injection)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Modal injection complete.")
