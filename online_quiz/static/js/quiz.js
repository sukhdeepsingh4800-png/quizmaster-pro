// All question cards
const questions = document.querySelectorAll(".question-card");

let currentQuestion = 0;

// Buttons
const nextBtn = document.getElementById("nextBtn");
const prevBtn = document.getElementById("prevBtn");
const submitBtn = document.getElementById("submitBtn");

// Progress Bar
const progressBar = document.getElementById("progressBar");

// Palette Buttons
const paletteButtons = document.querySelectorAll(".palette-btn");

// ---------------- Show Question ----------------

function showQuestion(index) {

    questions.forEach((question) => {
        question.style.display = "none";
    });

    questions[index].style.display = "block";

    prevBtn.style.display =
        index === 0 ? "none" : "inline-block";

    nextBtn.style.display =
        index === questions.length - 1
            ? "none"
            : "inline-block";

    submitBtn.style.display =
        index === questions.length - 1
            ? "inline-block"
            : "none";

    // Progress
    let progress =
        ((index + 1) / questions.length) * 100;

    progressBar.style.width = progress + "%";
    progressBar.innerHTML = Math.round(progress) + "%";

    // Highlight Current Palette Button
    paletteButtons.forEach(btn => {
        btn.classList.remove("btn-primary");
        btn.classList.add("btn-outline-secondary");
    });

    paletteButtons[index].classList.remove("btn-outline-secondary");
    paletteButtons[index].classList.add("btn-primary");
}

// First Question
showQuestion(currentQuestion);

// ---------------- Next ----------------

nextBtn.addEventListener("click", function () {

    if (currentQuestion < questions.length - 1) {

        currentQuestion++;

        showQuestion(currentQuestion);

    }

});

// ---------------- Previous ----------------

prevBtn.addEventListener("click", function () {

    if (currentQuestion > 0) {

        currentQuestion--;

        showQuestion(currentQuestion);

    }

});

// ---------------- Palette Click ----------------

paletteButtons.forEach((button, index) => {

    button.addEventListener("click", function () {

        currentQuestion = index;

        showQuestion(currentQuestion);

    });

});

// ---------------- Answered Color ----------------

const answers = document.querySelectorAll(".form-check-input");

answers.forEach(answer => {

    answer.addEventListener("change", function () {

        const questionCard = this.closest(".question-card");

        const index =
            [...questions].indexOf(questionCard);

        paletteButtons[index].classList.remove(
            "btn-outline-secondary",
            "btn-primary"
        );

        paletteButtons[index].classList.add("btn-success");

    });

});

// ================= Submit Confirmation =================

const quizForm = document.getElementById("quizForm");

quizForm.addEventListener("submit", function (e) {

    let attempted = 0;

    questions.forEach(question => {

        if (question.querySelector("input[type='radio']:checked")) {
            attempted++;
        }

    });

    let remaining = questions.length - attempted;

    let confirmSubmit = confirm(
        "⚠ Submit Quiz?\n\n" +
        "Attempted Questions : " + attempted +
        "\nRemaining Questions : " + remaining +
        "\n\nClick OK to Submit."
    );

    if (!confirmSubmit) {

        e.preventDefault();

    }

});