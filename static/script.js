// Wait until page loads
document.addEventListener("DOMContentLoaded", function () {

    // Elements
    const form = document.querySelector("form");
    const textarea = document.getElementById("message");
    const predictBtn = document.querySelector(".predict-btn");
    const clearBtn = document.getElementById("clearBtn");

    // ==========================
    // Predict Button Animation
    // ==========================

    form.addEventListener("submit", function () {

        predictBtn.disabled = true;

        predictBtn.innerHTML = `
            <i class="fa-solid fa-spinner fa-spin"></i>
            Analyzing...
        `;

    });

    // ==========================
    // Clear Button
    // ==========================

    clearBtn.addEventListener("click", function () {
    window.location.href = "/";
});

    // ==========================
    // Result Animation
    // ==========================

    const result = document.querySelector(".result-card");

    if (result) {

        result.style.opacity = "0";
        result.style.transform = "translateY(20px)";

        setTimeout(function () {

            result.style.transition = "0.6s ease";
            result.style.opacity = "1";
            result.style.transform = "translateY(0px)";

        }, 200);

    }

});