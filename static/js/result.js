
   // result.js
document.addEventListener("DOMContentLoaded", function () {
    // Get result from localStorage
    const resultData = JSON.parse(localStorage.getItem("riskResult"));

    if (!resultData) {
        console.error("No risk data found in localStorage");
        document.getElementById("riskLevel").innerText = "No data";
        return;
    }

    console.log("Loaded result:", resultData);

    // 1. Set Overall Risk Level
    const riskLevelEl = document.getElementById("riskLevel");
    riskLevelEl.innerText = resultData.Risk_Level || "Unknown";

    // Optional tagline
    const riskTaglineEl = document.getElementById("riskTagline");
    riskTaglineEl.innerText = `Probability: ${resultData["Risk_Probability (%)"] || 0}%`;

    // 2. Render Donut / Gauge Chart (Risk Probability)
    const ctxGauge = document.getElementById("riskGauge").getContext("2d");
    new Chart(ctxGauge, {
        type: "doughnut",
        data: {
            labels: ["Risk", "Remaining"],
            datasets: [{
                data: [resultData["Risk_Probability (%)"] || 0, 100 - (resultData["Risk_Probability (%)"] || 0)],
                backgroundColor: ["#dc3545", "#e9ecef"],
                borderWidth: 1
            }]
        },
        options: {
            cutout: "70%",
            responsive: true,
            plugins: {
                legend: { display: false },
                tooltip: { enabled: true }
            }
        }
    });

    // 3. Category-wise Bar Chart
    const categories = resultData.Category_Risk_Breakdown || {};
    const ctxCategory = document.getElementById("categoryChart").getContext("2d");
    new Chart(ctxCategory, {
        type: "bar",
        data: {
            labels: Object.keys(categories),
            datasets: [{
                label: "Risk %",
                data: Object.values(categories),
                backgroundColor: "#0d6efd"
            }]
        },
        options: {
            responsive: true,
            scales: {
                y: { beginAtZero: true, max: 100 }
            },
            plugins: {
                legend: { display: false }
            }
        }
    });

    // 4. Key Risk Drivers (Top 3 categories with highest risk)
    const riskFactorsEl = document.getElementById("riskFactors");
    const sortedCategories = Object.entries(categories).sort((a,b) => b[1]-a[1]);
    riskFactorsEl.innerHTML = sortedCategories.map(([cat, val]) => `<li>${cat}: ${val}%</li>`).join("");

    // 5. Recommendations (dummy for now)
    const recommendationsEl = document.getElementById("recommendations");
    recommendationsEl.innerHTML = sortedCategories.map(([cat, val]) => {
        if(val > 50) return `<li>Improve ${cat} security controls</li>`;
        else return `<li>${cat} risk acceptable</li>`;
    }).join("");

    // 6. Executive Summary
    const execSummaryEl = document.getElementById("executiveSummary");
    execSummaryEl.innerText = `Your organization has a ${resultData.Risk_Level} overall risk level with a probability of ${resultData["Risk_Probability (%)"]}%. Focus on the highest risk categories: ${sortedCategories.map(c=>c[0]).join(", ")}.`;
});
