document.addEventListener("DOMContentLoaded", function () {

    const canvas = document.getElementById("scoreChart");

    if (!canvas) return;

    const labels = JSON.parse(canvas.dataset.labels || "[]");
    const scores = JSON.parse(canvas.dataset.scores || "[]");

    new Chart(canvas, {

        type: "line",

        data: {

            labels: labels,

            datasets: [

                {

                    label: "Quiz Performance",

                    data: scores,

                    borderColor: "#00E5FF",

                    backgroundColor: "rgba(0,229,255,0.15)",

                    fill: true,

                    borderWidth: 4,

                    tension: 0.45,

                    pointRadius: 6,

                    pointHoverRadius: 10,

                    pointBackgroundColor: "#ffffff",

                    pointBorderColor: "#00E5FF",

                    pointBorderWidth: 3

                }

            ]

        },

        options: {

            responsive: true,

            maintainAspectRatio: false,

            animation: {

                duration: 2500

            },

            plugins: {

                legend: {

                    labels: {

                        color: "#ffffff",

                        font: {

                            size: 15,

                            weight: "bold"

                        }

                    }

                }

            },

            scales: {

                x: {

                    ticks: {

                        color: "#d1d5db"

                    },

                    grid: {

                        color: "rgba(255,255,255,0.08)"

                    }

                },

                y: {

                    min: 0,

                    max: 100,

                    ticks: {

                        color: "#d1d5db",

                        stepSize: 10

                    },

                    grid: {

                        color: "rgba(255,255,255,0.08)"

                    }

                }

            }

        }

    });

});