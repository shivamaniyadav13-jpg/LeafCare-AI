
const leafImage = document.getElementById("leafImage");
const preview = document.getElementById("preview");
const analyzeButton = document.getElementById("analyzeButton");
const message = document.getElementById("message");

// When the user selects an image
leafImage.addEventListener("change", function () {

    const file = leafImage.files[0];

    if (!file) {
        preview.style.display = "none";
        analyzeButton.disabled = true;
        return;
    }

    // Check whether the selected file is an image
    if (!file.type.startsWith("image/")) {
        message.textContent = "Please select a valid image.";
        preview.style.display = "none";
        analyzeButton.disabled = true;
        return;
    }

    // Display the selected image
    const imageURL = URL.createObjectURL(file);

    preview.src = imageURL;
    preview.style.display = "block";

    message.textContent = "Image uploaded successfully!";
    analyzeButton.disabled = false;
});

// Analyze button
analyzeButton.addEventListener("click", async function () {
    const file = leafImage.files[0];

    if (!file) {
        message.textContent = "Please select an image first.";
        return;
    }

    const formData = new FormData();
    formData.append("leafImage", file);

    message.textContent = "Uploading image...";

    try {
        const response = await fetch("/upload", {
            method: "POST",
            body: formData
        });

        const result = await response.json();
        if (response.ok && result.disease) {
    message.textContent =
        `Predicted Disease: ${result.disease} | Confidence: ${result.confidence}%`;
} else {
    message.textContent = result.message;
}
        

        console.log(result);

    } catch (error) {
        message.textContent = "Upload failed. Please try again.";
        console.error(error);
    }
});
