document.getElementById("generateBtn").addEventListener("click", async () => {
    const text = document.getElementById("userInput").value;

    const response = await fetch("http://127.0.0.1:8000/generate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text }),
    });

    const data = await response.json();
    document.getElementById("output").innerText = data.episode;
});
