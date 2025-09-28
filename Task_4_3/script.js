document.getElementById("click-btn").addEventListener("click", () => {
    fetch("/increment", { method: "POST" })
        .then(response => response.json())
        .then(data => {
            document.getElementById("count").textContent = data.count;
        });
});
