# Project Structure: Frontend and Backend

## Overview
This is a **Machine Learning Web Application** for predicting house prices in India. The project consists of two main components: **Frontend** and **Backend**.

---

## 🎨 FRONTEND

**Location:** `templates/index.html`

**What it is:**
- A **single-page web application** (HTML file with embedded CSS and JavaScript)
- Provides a user-friendly interface for entering house details
- Displays the predicted house price to the user

**Technologies Used:**
- **HTML5** - Structure and content
- **CSS3** - Styling (custom styles with gradients and modern UI)
- **JavaScript** - Form handling and API communication
- **Bootstrap 5** - Responsive design framework
- **Font Awesome** - Icons

**Key Features:**
- Beautiful, modern UI with dark theme
- Form validation
- Real-time price prediction
- Loading indicators
- Error handling
- Sample data filler for testing

**How it works:**
1. User fills out a form with house details (location, size, amenities, etc.)
2. JavaScript collects the form data
3. Sends a POST request to the backend API at `http://127.0.0.1:9696/predict`
4. Receives the predicted price and displays it to the user

---

## ⚙️ BACKEND

**Location:** `predict.py`

**What it is:**
- A **Flask web server** that serves the ML model
- Provides REST API endpoints for predictions
- Handles the machine learning model inference

**Technologies Used:**
- **Python** - Programming language
- **Flask** - Web framework
- **Waitress** - Production WSGI server
- **Flask-CORS** - Cross-Origin Resource Sharing support
- **XGBoost** - Machine learning model (loaded from `model.bin`)
- **Scikit-learn** - DictVectorizer for feature transformation
- **Pickle** - Model serialization

**Key Features:**
- REST API endpoint: `/predict` (POST)
- Web interface endpoint: `/` (GET) - serves the frontend HTML
- Image serving: `/1_ELEVATION.jpg` (GET)
- Error handling and logging
- CORS enabled for cross-origin requests

**API Endpoints:**
1. **GET /** - Serves the frontend HTML page
2. **POST /predict** - Receives house data, returns predicted price
3. **GET /1_ELEVATION.jpg** - Serves background image

**How it works:**
1. Loads the trained ML model from `model.bin` on startup
2. Receives JSON data with house features via POST request
3. Transforms the data using DictVectorizer
4. Makes prediction using the XGBoost model
5. Returns the predicted price in JSON format

---

## 🔄 How Frontend and Backend Work Together

```
User → Frontend (HTML/JS) → Backend API (Flask) → ML Model → Prediction → Backend → Frontend → User
```

1. **User opens browser** → Navigates to `http://localhost:9696/`
2. **Backend serves HTML** → Frontend page loads in browser
3. **User fills form** → Enters house details in the web form
4. **Frontend sends request** → JavaScript sends POST request to `/predict` endpoint
5. **Backend processes** → Flask receives data, transforms it, runs ML model
6. **Backend returns result** → Sends predicted price back as JSON
7. **Frontend displays result** → JavaScript updates the page with predicted price

---

## 📁 Project Files

### Backend Files:
- `predict.py` - Main Flask application (BACKEND)
- `train.py` - Script to train the ML model
- `model.bin` - Trained XGBoost model (serialized)
- `predict_test.py` - Test script for the API
- `requirements.txt` - Python dependencies

### Frontend Files:
- `templates/index.html` - Web interface (FRONTEND)

### Data Files:
- `data/india_housing_prices.csv` - Training dataset

### Other Files:
- `README.md` - Project documentation
- `Dockerfile` - Docker configuration
- `Pipfile` / `Pipfile.lock` - Pipenv dependencies

---

## 🚀 How to Run the Project

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Start the Backend Server
```bash
python predict.py
```

The server will start on `http://localhost:9696`

### Step 3: Access the Frontend
Open your web browser and navigate to:
```
http://localhost:9696/
```

### Step 4: Test the API (Optional)
```bash
python predict_test.py
```

---

## 🐛 Fixes Applied

### 1. Fixed DictVectorizer Usage
- **Issue:** `dv.transform(data)` was receiving a single dictionary instead of a list
- **Fix:** Changed to `dv.transform([data])` - wrapped data in a list
- **Location:** `predict.py` line 29

### 2. Fixed Prediction Array Extraction
- **Issue:** Model prediction returns an array, but code was using it directly
- **Fix:** Extract first element: `y_pred[0]`
- **Location:** `predict.py` line 33

### 3. Removed GPU-Specific Parameters
- **Issue:** `train.py` had GPU-specific parameters that would fail on CPU-only systems
- **Fix:** Removed `device='cuda'` and `tree_method='hist'` parameters
- **Location:** `train.py` lines 100-101

### 4. Added Error Handling
- **Issue:** No error handling in the predict endpoint
- **Fix:** Added try-catch block with proper error responses
- **Location:** `predict.py` lines 23-41

### 5. Improved Server Configuration
- **Issue:** Server binding to `0.0.0.0` might have issues on Windows
- **Fix:** Changed to `127.0.0.1` for better Windows compatibility
- **Location:** `predict.py` line 55

---

## 📊 Summary

- **Frontend:** `templates/index.html` - User interface (HTML/CSS/JavaScript)
- **Backend:** `predict.py` - Flask server with ML model (Python)
- **Communication:** Frontend sends HTTP POST requests to Backend API
- **Model:** XGBoost regression model trained on Indian housing data
- **Port:** 9696

The application is now ready to run! Start the backend server and access the frontend through your web browser.

