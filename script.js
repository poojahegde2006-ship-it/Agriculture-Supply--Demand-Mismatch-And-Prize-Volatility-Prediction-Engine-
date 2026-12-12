async function getCropInfo() {

    const crop = document.getElementById("crop").value;
    const market = document.getElementById("market").value;

    const result = document.getElementById("cropResult");

    result.innerText = "Loading crop information...";

    try {

        const response = await fetch(
            `/api/crop?crop=${encodeURIComponent(crop)}&market=${encodeURIComponent(market)}`
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Crop information unavailable");
        }

        result.innerHTML = `
            <h3>Crop Information</h3>
            Crop: ${data.crop}<br>
            Market: ${data.market}<br>
            Price: ₹${data.price_per_quintal} per quintal<br>
            Source: ${data.data_type}
        `;

    } catch (error) {

        result.innerText = "Error: " + error.message;

    }
}

function planRoute() {

    const start = document.getElementById("start").value;
    const destination =
        document.getElementById("destination").value;

    const result = document.getElementById("routeResult");

    if (start.trim() === "" || destination.trim() === "") {
        result.innerText = "Please enter both locations.";
        return;
    }

    result.innerText =
        "Route request received: " + start +
        " to " + destination +
        ". Live route calculation will be connected next.";
}

function showRecommendation() {

    document.getElementById("recommendationResult").innerText =
        "Market recommendation module will be connected " +
        "to crop prices and transportation costs next.";
}