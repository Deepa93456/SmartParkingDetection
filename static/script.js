function updateClock() {
    const now = new Date();

    document.getElementById("clock").innerHTML =
        now.toLocaleDateString() + " | " +
        now.toLocaleTimeString();
}

function updatePercentage() {
    const total = parseInt(document.getElementById("total").innerText);
    const occupied = parseInt(document.getElementById("occupied").innerText);

    if (total > 0) {
        const percentage = Math.round((occupied / total) * 100);
        document.getElementById("percentage").innerText = percentage + "%";
    }
}

setInterval(() => {
    updateClock();
    updatePercentage();
}, 1000);

updateClock();
updatePercentage();