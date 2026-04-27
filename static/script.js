console.log("JS is running");

// simple test chart
new Chart(document.getElementById("oceanChart"), {
    type: "bar",
    data: {
        labels: ["A", "B", "C"],
        datasets: [{
            label: "Test",
            data: [10, 20, 30]
        }]
    }
});
