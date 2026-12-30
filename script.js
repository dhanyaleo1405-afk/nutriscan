
const imageInput = document.getElementById("imageInput");
const preview = document.getElementById("preview");
const analyzeBtn = document.getElementById("analyzeBtn");
const foodSelect = document.getElementById("foodSelect");
const result = document.getElementById("result");

let selectedImage = null;

// Display uploaded image
imageInput.addEventListener("change", function () {
    selectedImage = this.files[0];

    if (selectedImage) {
        preview.innerHTML = "";

        const image = document.createElement("img");
        image.src = URL.createObjectURL(selectedImage);
        image.style.width = "300px";
        image.style.borderRadius = "12px";

        preview.appendChild(image);
        result.innerHTML = "";
    }
});

// Send image to Flask backend
analyzeBtn.addEventListener("click", async function () {

    if (!selectedImage) {
        result.innerHTML = "Please upload an image first.";
        return;
    }

    if (!foodSelect.value) {
        result.innerHTML = "Please select a food item.";
        return;
    }

    const formData = new FormData();

    formData.append("image", selectedImage);
    formData.append("food_name", foodSelect.value);

    result.innerHTML = "Analyzing food...";

    try {
        const response = await fetch(
            "http://127.0.0.1:5000/analyze",
            {
                method: "POST",
                body: formData
            }
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Analysis failed");
        }

        result.innerHTML = `
            <h2>Food Analysis Result</h2>
            <h3>${data.food_name.toUpperCase()}</h3>
            <p>Category: ${data.category}</p>
            <p>Calories: ${data.nutrition.calories} kcal</p>
            <p>Protein: ${data.nutrition.protein} g</p>
            <p>Carbohydrates: ${data.nutrition.carbs} g</p>
            <p>Fat: ${data.nutrition.fat} g</p>
            <p><b>Values are approximate per 100g.</b></p>
        `;

    } catch (error) {
        result.innerHTML = "Error: " + error.message;
    }
});
