console.log("✅ main.js loaded");

document.addEventListener("DOMContentLoaded", () => {
    const form = document.getElementById("riskForm");

    if (!form) {
        console.error("❌ riskForm not found");
        return;
    }

    form.addEventListener("submit", async function (e) {
        e.preventDefault();

        const formData = new FormData(form);
        let payload = {};

        formData.forEach((value, key) => {
            payload[key] = value;
        });

        console.log("📤 Sending data:", payload);

        try {
            const response = await fetch("/predict", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(payload)
            });

            if (!response.ok) {
                throw new Error("Prediction failed");
            }

            const result = await response.json();
            console.log("📥 Received result:", result);

            localStorage.setItem("riskResult", JSON.stringify(result));
            window.location.href = "/results";

        } catch (err) {
            console.error(err);
            alert("Error analyzing risk. Try again.");
        }
    });
});
