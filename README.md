# Forest Fire Prediction

This is a **Team Project** aimed at predicting forest fire risks using a hybrid Machine Learning approach. It features a robust web application for monitoring and early detection.
---
## ⚙️ Key Features

* ✅ **Real-Time ML Prediction**: Integrated Flask-based ML service using a pre-trained model.
* ✅ **Hybrid Data Sources**: Fetches live weather (OpenWeather), NDVI (Google Earth Engine), and Terrain (Open-Elevation) data.
* ✅ **Odisha Focused**: Specifically optimized for the geographical and climatic conditions of Odisha.
* ✅ **Risk Classification**: Classifies fire risk into **NO RISK, LOW, MODERATE, and HIGH** categories with real-time probability scores.
* ✅ **Secure Authentication**: JWT-based login, signup, and session management.
* ✅ **Database Integration**: Saves history and predictions to MongoDB for logged-in users.
* ✅ **Responsive Dashboard**: Beautifully designed UI with real-time feedback and notifications.

---

## 📊 Dataset & Model

* 🔹 **Made from Absolute Scratch**: The dataset used for this project was custom-built by our team. We gathered raw data from satellite imagery, climate records, and historical fire incidents to create a unique, high-quality feature set.
* 🔹 **Feature Engineering**: Includes Temperature, Humidity, Wind Speed, NDVI (Vegetation Index), Slope, Aspect, and custom features like **veg_dryness** and **LST_C**.
* 🔹 **Advanced Logic**: Incorporates **Monotonic Logic** to boost risk assessment based on extreme environmental conditions.

---

🧠 Tech Stack

**Frontend:**
- React.js with Vite
- Tailwind CSS (for modern aesthetics)
- React Toastify & SweetAlert2

**Backend:**
- Node.js & Express.js (User & Data management)
- MongoDB with Mongoose
- JWT & Bcrypt.js (Security)

**Machine Learning:**
- Python & Flask
- Scikit-learn (Model training & prediction)
- Joblib (Model serialization)
- Pandas & NumPy

🗂️ Project Structure

```text
FOREST-FIRE-PREDICTION/
├── fireguard-ai/       # React Frontend (Vite)
├── server/             # Express Backend (Node.js)
│   ├── Controllers/
│   ├── Models/
│   ├── Routes/
│   ├── index.js        # Backend Entry Point
│   └── model/          # ML Flask Service
│       ├── app.py      # Flask Predict API
│       ├── final_fire_model.pkl
│       └── Odisha_Fire_Features_FINAL_ML_READY.csv
└── venv/               # Python Virtual Environment
```

🧩 Installation & Setup

1️⃣ **Clone the Repository**
```bash
git clone https://github.com/Trisha8010/Forest-Fire-Prediction-and-Probability-Mapping.git
cd Forest-Fire-Prediction-and-Probability-Mapping
```

2️⃣ **Environment Variables Setup**
```bash
# Copy the example environment file
cp .env.example .env

# Edit the .env file with your actual API keys and configuration
# You need to set up the following variables:
```

**Required Environment Variables:**
- `MONGO_URL` - MongoDB connection string
- `PORT` - Backend server port (default: 4000)
- `TOKEN_KEY` - JWT secret key for authentication
- `OPENWEATHER_KEY` - OpenWeatherMap API key
- `MAILBOXLAYER_KEY` - MailboxLayer API key for email validation
- `EMAIL` - Gmail address for verification emails
- `EMAIL_PASS` - Gmail app password (not regular password)
- `TWILIO_ACCOUNT_SID` - Twilio account SID (for SMS alerts)
- `TWILIO_AUTH_TOKEN` - Twilio auth token
- `TWILIO_PHONE_NUMBER` - Twilio phone number
- `AGRO_POLY_ID` - Agro API polygon ID

**Google Earth Engine Setup:**
- Download your Google Earth Engine service account JSON file
- Rename it to `gee-service-account.json` and place it in `server/model/`
- Set `GEE_SERVICE_ACCOUNT` and `GEE_KEY_FILE` in `server/model/.env`

3️⃣ **Large File Setup (`landcover.tif` — ~181 MB)**
`final_fire_model.pkl`, `training_frontiers.pkl`, `Odisha_Fire_Features_FINAL_ML_READY.csv`, and `monotonic_balanced_results.csv` are included directly in this repository.

Because `landcover.tif` (~181 MB) exceeds GitHub's 100 MB file limit, it is hosted as a **GitHub Release asset** (`v1.0.0-data`). Download it automatically into `server/model/landcover.tif`:
```bash
cd server/model
python download_landcover.py
```
*(If the repository is private, pass `GITHUB_TOKEN=<token>` when running the script, or download `landcover.tif` manually from the [Releases](https://github.com/Trisha8010/Forest-Fire-Prediction-and-Probability-Mapping/releases/tag/v1.0.0-data) page and place it in `server/model/`.)*

4️⃣ **Machine Learning Setup (Flask)**
```bash
cd server/model
# Activate your venv and install dependencies
pip install -r requirements.txt
python app.py
```
*Server runs on http://localhost:5000*

5️⃣ **Backend Setup (Express)**
```bash
cd server
npm install
# Make sure .env file is configured in the server directory
npm start
```
*Server runs on http://localhost:4000*

6️⃣ **Frontend Setup (Vite)**
```bash
cd fireguard-ai
npm install
npm run dev
```
*Frontend runs locally via Vite*

🧾 API Routes

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| POST | `/api/auth/signup` | Register a new user |
| POST | `/api/auth/login` | Log in existing user |
| POST | `/predict` | **(ML Flask)** Get fire probability for a location |

👥 Team Project
