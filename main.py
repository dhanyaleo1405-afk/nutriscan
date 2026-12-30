
from flask import Flask, request, jsonify
from flask_cors import CORS
from PIL import Image
import io

app = Flask(__name__)
CORS(app)

# --------------------------------
# NUTRITION DATASET
# --------------------------------

FOOD_DATASET = {
    "idli": {
        "category": "Homemade",
        "calories": 130,
        "protein": 3.9,
        "carbs": 28,
        "fat": 0.2
    },
    "dosa": {
        "category": "Homemade",
        "calories": 168,
        "protein": 4,
        "carbs": 29,
        "fat": 3.7
    },
    "chapati": {
        "category": "Homemade",
        "calories": 297,
        "protein": 9,
        "carbs": 46,
        "fat": 7.5
    },
    "upma": {
        "category": "Homemade",
        "calories": 150,
        "protein": 4,
        "carbs": 25,
        "fat": 4
    },
    "curd rice": {
        "category": "Homemade",
        "calories": 130,
        "protein": 3.5,
        "carbs": 20,
        "fat": 2.5
    },
    "burger": {
        "category": "Junk",
        "calories": 295,
        "protein": 17,
        "carbs": 30,
        "fat": 12
    },
    "pizza": {
        "category": "Junk",
        "calories": 266,
        "protein": 11,
        "carbs": 33,
        "fat": 10
    },
    "french fries": {
        "category": "Junk",
        "calories": 312,
        "protein": 3.4,
        "carbs": 41,
        "fat": 15
    },
    "potato chips": {
        "category": "Junk",
        "calories": 536,
        "protein": 7,
        "carbs": 53,
        "fat": 35
    },
    "donut": {
        "category": "Junk",
        "calories": 452,
        "protein": 4.9,
        "carbs": 51,
        "fat": 25
    }
}


# --------------------------------
# HOME API
# --------------------------------

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "NutriScan AI Backend Running!"
    })


# --------------------------------
# GET FOOD INFORMATION
# --------------------------------

@app.route("/foods", methods=["GET"])
def get_foods():
    return jsonify(FOOD_DATASET)


# --------------------------------
# FOOD ANALYSIS API
# --------------------------------

@app.route("/analyze", methods=["POST"])
def analyze_food():

    if "image" not in request.files:
        return jsonify({
            "error": "No image uploaded"
        }), 400

    image_file = request.files["image"]

    try:
        image = Image.open(
            io.BytesIO(image_file.read())
        )

        image.verify()

    except Exception:
        return jsonify({
            "error": "Invalid image file"
        }), 400

    # Temporary manual food selection.
    # AI image recognition will be connected next.

    food_name = request.form.get("food_name", "").lower().strip()

    if food_name not in FOOD_DATASET:
        return jsonify({
            "error": "Food not found. Select a supported food name."
        }), 404

    details = FOOD_DATASET[food_name]

    return jsonify({
        "success": True,
        "food_name": food_name,
        "category": details["category"],
        "nutrition": details
    })


# --------------------------------
# START SERVER
# --------------------------------

if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
