document.getElementById("riskForm").addEventListener("submit", async function (e) {
    e.preventDefault();

    // Convert form data into JS object
    const formData = new FormData(this);
    let payload = {};

    formData.forEach((value, key) => {
        payload[key] = value;
    });

    console.log("Sending data to backend:", payload);

    try {
        // Send data to Flask backend
        const response = await fetch("/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(payload)
        });

        // If server error
        if (!response.ok) {
            throw new Error("Server error while predicting risk");
        }

        const result = await response.json();
        console.log("Received result:", result);

        // Save result for result page
        localStorage.setItem("riskResult", JSON.stringify(result));

        // Redirect to result page
        window.location.href = "/results";

    } catch (error) {
        console.error("Prediction failed:", error);
        alert("Something went wrong while analyzing risk. Please try again.");
    }
});
