const chart = document.getElementById("scoreChart");

if (chart) {

    const labels = JSON.parse(chart.dataset.labels);
    const scores = JSON.parse(chart.dataset.scores);

    const ctx = chart.getContext("2d");

    const gradient = ctx.createLinearGradient(0, 0, 0, 400);

    gradient.addColorStop(0, "rgba(34,197,94,0.45)");
    gradient.addColorStop(1, "rgba(34,197,94,0.02)");

    new Chart(ctx, {

        type: "line",

        data: {

            labels: labels,

            datasets: [

                {

                    label: "Performance %",

                    data: scores,

                    borderColor: "#22c55e",

                    backgroundColor: gradient,

                    fill: true,

                    tension: 0.45,

                    borderWidth: 4,

                    pointRadius: 6,

                    pointHoverRadius: 9,

                    pointBackgroundColor: "#22c55e",

                    pointBorderColor: "#ffffff",

                    pointBorderWidth: 2,

                }

            ]

        },

        options: {

            responsive: true,

            maintainAspectRatio: false,

            interaction: {

                intersect: false,

                mode: "index"

            },

            plugins: {

                legend: {

                    display: true

                },

                tooltip: {

                    backgroundColor: "#111827",

                    titleColor: "#fff",

                    bodyColor: "#fff",

                    padding: 12,

                    cornerRadius: 10

                }

            },

            scales: {

                y: {

                    beginAtZero: true,

                    max: 100,

                    ticks: {

                        callback: function(value){

                            return value + "%";

                        }

                    },

                    grid: {

                        color: "rgba(0,0,0,.08)"

                    }

                },

                x: {

                    grid: {

                        display: false

                    }

                }

            }

        }

    });

}   