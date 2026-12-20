// SECTION 1: WAIT FOR HTML DOCUMENT TO LOAD

document.addEventListener("DOMContentLoaded", function () {

    // Get the diabetes prediction form
    const form = document.getElementById("diabetes-form");

    // Get the age input field
    const age = document.getElementById("age");

    // Get the edit button
    const editButton = document.getElementById("edit-btn");

    // Get the prediction result card
    const resultCard = document.querySelector(".result-card");


    // SECTION 2: VALIDATE USER INPUT

    if (form) {

        form.addEventListener("submit", function (event) {

            // Check whether all required fields are completed
            if (!form.checkValidity()) {

                event.preventDefault();

                form.reportValidity();

                return;
            }

            // Check whether age is within the allowed range
            const ageValue = Number(age.value);

            if (ageValue < 1 || ageValue > 120) {

                event.preventDefault();

                alert("Please enter a valid age between 1 and 120.");

                age.focus();
            }

        });

    }


    // SECTION 3: SCROLL TO FORM FOR EDITING

    if (editButton && form) {

        editButton.addEventListener("click", function () {

            form.scrollIntoView({
                behavior: "smooth",
                block: "start"
            });

        });

    }


    // SECTION 4: SCROLL TO PREDICTION RESULT

    if (resultCard) {

        resultCard.scrollIntoView({
            behavior: "smooth",
            block: "center"
        });

    }

});