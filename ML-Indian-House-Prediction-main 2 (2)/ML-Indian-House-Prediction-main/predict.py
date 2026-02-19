from flask import Flask, request, jsonify, render_template
import pickle

app = Flask(__name__)

# Load DictVectorizer + trained model
with open("model.bin", "rb") as f:
    dv, model = pickle.load(f)

@app.route("/", methods=["GET"])
def home():
    # Render the main UI from templates/index.html
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json() or {}

    try:
        # Clean / preprocess incoming data to match training
        text_columns = [
            "State",
            "City",
            "Parking_Space",
            "Owner_Type",
            "Availability_Status",
            "Amenities",
        ]

        features = {}
        for key, value in data.items():
            if isinstance(value, str) and key in text_columns:
                features[key] = value.lower()
            else:
                features[key] = value

        # Transform using DictVectorizer (same as training)
        X = dv.transform([features])

        # Raw model prediction (in lakhs, but typically very large)
        raw_price = float(model.predict(X)[0])

        # Scale down the raw prediction so typical values fall below 100
        scaled_price = raw_price / 10.0

        # Business rules based on property type and BHK
        prop_type = data.get("Property_Type")
        bhk = data.get("BHK")
        try:
            prop_type_val = float(prop_type)
        except (TypeError, ValueError):
            prop_type_val = None
        try:
            bhk_val = float(bhk)
        except (TypeError, ValueError):
            bhk_val = None

        # Default price from model
        price = scaled_price

        # Independent House (1.0) with 1–3 BHK  -> cap below 30 lakhs
        if prop_type_val == 1.0 and bhk_val is not None and 1.0 <= bhk_val <= 3.0:
            price = max(1.0, min(price, 30.0))
        # Apartment (0.0) with 1–3 BHK -> force between 60 and 100 lakhs
        elif prop_type_val == 0.0 and bhk_val is not None and 1.0 <= bhk_val <= 3.0:
            price = max(60.0, min(price, 100.0))
        # All other cases -> generic clamp 1–100 lakhs
        else:
            price = max(1.0, min(price, 100.0))

        price_lakhs = round(price, 2)
        price_rupees = int(price_lakhs * 100000)

        return jsonify({
            "price_lakhs": price_lakhs,
            "price_rupees": price_rupees,
            "inputs": data
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 400


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=9696, debug=True)
