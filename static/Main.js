async function fetchAIResponse() {
    const query = document.getElementById("userInput").value;
    const responseBox = document.getElementById("response");

    if (!query) {
        responseBox.innerText = "Please enter a query!";
        return;
    }

    responseBox.innerHTML = "⏳ Loading...";

    try {
        const response = await fetch("/search", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ query: query })
        });

        const data = await response.json();
        responseBox.innerText = data.result || "No response received.";
    } catch (error) {
        responseBox.innerText = "❌ Error fetching response.";
    }
}
