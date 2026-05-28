# 🌾 Ministry of Agriculture & Farmers Welfare — Web Portal

> A modern, feature-rich static web portal conceptualized for the **Ministry of Agriculture & Farmers Welfare, Government of India**. It serves as a comprehensive digital platform to disseminate information regarding agricultural schemes, policies, crop encyclopedia, and farmer welfare programs.

---

## ✨ Features

### 🏠 Home Page
- **Hero Banner** with animated headline — *"Empowering Farmers, Enriching India"*
- **Live News Ticker** displaying the latest government updates (e.g., Digital Agriculture Mission, MSP announcements)
- **PM's Vision Video** — Embedded YouTube video showcasing the Prime Minister's vision to transform India's agriculture
- **Key Initiatives Cards** — Agriculture Infrastructure Fund, ATMA, PM-Kisan Samman Nidhi with images and descriptions

### 🌿 Crops of India — Interactive Encyclopedia
- **12 Major Crops** with detailed information cards:
  | Crop | Season | Category | Top States |
  |------|--------|----------|------------|
  | Rice (Paddy) | Kharif | Cereal | West Bengal, Uttar Pradesh, Punjab |
  | Maize (Corn) | Kharif | Cereal | Madhya Pradesh, Karnataka, Maharashtra |
  | Soybean | Kharif | Oilseed/Pulse | Madhya Pradesh, Maharashtra, Rajasthan |
  | Groundnut | Kharif | Oilseed | Gujarat, Rajasthan, Andhra Pradesh |
  | Wheat | Rabi | Cereal | Uttar Pradesh, Madhya Pradesh, Punjab |
  | Mustard | Rabi | Oilseed | Rajasthan, Madhya Pradesh, Haryana |
  | Gram (Chickpea) | Rabi | Pulse | Madhya Pradesh, Rajasthan, Maharashtra |
  | Sugarcane | Cash Crop | Cash Crop | Uttar Pradesh, Maharashtra, Karnataka |
  | Cotton | Cash Crop | Fiber | Gujarat, Maharashtra, Telangana |
  | Tea | Cash Crop | Plantation | Assam, West Bengal, Tamil Nadu |
  | Turmeric | Spices | Spice | Telangana, Maharashtra, Tamil Nadu |
  | Mango | Horticulture | Fruit | Uttar Pradesh, Andhra Pradesh, Karnataka |

- **Category Filters** — Filter crops by: All, Kharif, Rabi, Cash Crops, Spices, Horticulture
- **Click-to-View Modal** — Each crop card opens a detailed popup with:
  - Real crop images with gradient overlay header
  - Hindi & English names with scientific name
  - Season & crop-type tags
  - Description paragraph
  - Growing conditions (climate, soil, water needs)
  - Major producing states (highlighted top producer)
  - Key uses & applications
- **Hover Animations** — Cards lift with shadow on hover for interactive feel

### 🌐 Bilingual Support (English / Hindi)
- Language toggle buttons in the navigation bar
- Dynamic content translation using `data-i18n` attributes
- Managed via `js/language.js` translation dictionary

### 📄 Additional Pages
- **About Us** (`about.html`) — Ministry information and leadership profiles
- **Schemes** (`schemes.html`) — Flagship agricultural programs and initiatives
- **Contact Us** (`contact.html`) — Address, phone, email, and important links

---

## 🛠️ Technologies Used

| Technology | Purpose |
|-----------|---------|
| **HTML5** | Semantic structure and content |
| **CSS3** | Custom styling, animations, glassmorphism effects |
| **Vanilla JavaScript** | Dynamic interactions, filtering, modals, language switching |
| **Google Fonts** | Inter (sans-serif), Merriweather (serif) |
| **FontAwesome 6.4.0** | Icons throughout the portal |
| **YouTube Embed API** | PM's Vision video integration |

---

## 📁 Project Structure

```text
agriculture_gov_india/
│
├── assets/                    # Images, logos, and media files
│   ├── crops/                 # Real crop images (rice, wheat, maize, etc.)
│   ├── logo.png               # Ministry logo
│   ├── banner.jpg             # Hero section banner
│   ├── audio_agri.mp3         # Audio content
│   └── *.jpg / *.png          # Scheme images, leadership photos
│
├── css/
│   └── style.css              # Main stylesheet (design system, layout, animations)
│
├── js/
│   ├── main.js                # Core JavaScript (navigation, ticker, interactions)
│   └── language.js            # Bilingual translation dictionary (EN/HI)
│
├── index.html                 # Main landing page (hero, video, crops, initiatives)
├── about.html                 # About the ministry
├── schemes.html               # Agricultural schemes and programs
├── contact.html               # Contact information
│
├── generate_crops.py          # Utility: Generates crop card HTML
├── generate_modal.py          # Utility: Generates crop modal data/JS
├── download_images.py         # Utility: Downloads crop images
│
└── README.md                  # Project documentation (this file)
```

---

## 🚀 Setup & Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/pawaralok8888-oss/ministry-of-agriculture-india.git
   ```

2. **Open the project folder:**
   ```bash
   cd ministry-of-agriculture-india
   ```

3. **Launch in browser:**
   Simply open `index.html` in your preferred web browser — no build tools or server required.

> **Tip:** For the best experience, use a modern browser (Chrome, Firefox, Edge) with JavaScript enabled.

---

## 🎨 Design Highlights

- **Premium UI/UX** — Modern card-based layout with smooth animations and transitions
- **Responsive Design** — Fully accessible on Desktop, Tablet, and Mobile devices
- **Gradient Overlays** — Modal headers use real crop images with dark gradient for text readability
- **Color-coded Tags** — Season badges use distinct warm/cool palettes (Kharif: orange, Rabi: teal, Cash: green, Spices: red, Horticulture: pink)
- **Backdrop Blur** — Modal overlay uses `backdrop-filter: blur(5px)` for depth effect
- **Micro-animations** — Card hover lift, modal fade-in, smooth filter transitions

---

## 📸 Screenshots

> Open `index.html` locally to explore the full interactive experience.

---

## ⚠️ Disclaimer

This website is developed as a **conceptual design** for educational and portfolio purposes. It is not affiliated with or endorsed by the actual Ministry of Agriculture & Farmers Welfare, Government of India.

---

## 📜 License

© 2026 — Conceptual Design Project. All rights reserved.
