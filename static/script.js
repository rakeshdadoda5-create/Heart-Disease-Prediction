// =========================================
// Heart Disease Prediction System
// FINAL script.js
// =========================================



// ===============================
// Loader
// ===============================

window.addEventListener("load", function () {

    const loader = document.getElementById("loader");

    if (loader) {

        loader.style.display = "none";

    }

});





// ===============================
// Form Validation
// ===============================


document.addEventListener("DOMContentLoaded", function () {


    const form = document.getElementById("predictionForm");


    if (form) {


        form.addEventListener("submit", function (e) {


            const age = parseInt(
                document.getElementsByName("age")[0].value
            );


            const bp = parseInt(
                document.getElementsByName("trestbps")[0].value
            );


            const chol = parseInt(
                document.getElementsByName("chol")[0].value
            );


            const hr = parseInt(
                document.getElementsByName("thalach")[0].value
            );



            if (age < 1 || age > 120) {

                alert("Please enter a valid Age.");

                e.preventDefault();

                return;

            }




            if (bp < 50 || bp > 250) {

                alert("Please enter a valid Blood Pressure.");

                e.preventDefault();

                return;

            }




            if (chol < 100 || chol > 700) {

                alert("Please enter a valid Cholesterol value.");

                e.preventDefault();

                return;

            }




            if (hr < 50 || hr > 250) {

                alert("Please enter a valid Maximum Heart Rate.");

                e.preventDefault();

                return;

            }


        });


    }


});







// ===============================
// Button Hover Effect
// ===============================


const buttons = document.querySelectorAll(".btn");


buttons.forEach(btn => {


    btn.addEventListener("mouseenter", function () {

        btn.style.transform = "scale(1.05)";

    });



    btn.addEventListener("mouseleave", function () {

        btn.style.transform = "scale(1)";

    });



});







// ===============================
// Counter Animation
// ===============================


const counters = document.querySelectorAll(".counter");


counters.forEach(counter => {


    const update = () => {


        const target = Number(
            counter.innerText
                .replace("+", "")
                .replace("%", "")
        );


        let count = Number(
            counter.getAttribute("data-count")
        ) || 0;



        const increment = target / 80;



        if (count < target) {


            count += increment;


            counter.setAttribute(
                "data-count",
                count
            );



            counter.innerText = Math.ceil(count);



            requestAnimationFrame(update);


        }


    };


    update();


});








// ===============================
// Mobile Menu
// ===============================


document.addEventListener("DOMContentLoaded", function () {


    const menuBtn = document.querySelector(".menu-btn");

    const navLinks = document.querySelector(".nav-links");



    if (menuBtn && navLinks) {


        menuBtn.addEventListener("click", function () {


            navLinks.classList.toggle("active");


        });


    }


});








// ===============================
// Scroll Fade Animation
// ===============================


const fadeElements = document.querySelectorAll(".fade-in");



if (fadeElements.length > 0) {


    const observer = new IntersectionObserver((entries) => {


        entries.forEach(entry => {


            if (entry.isIntersecting) {


                entry.target.classList.add("show");


            }


        });



    });



    fadeElements.forEach(element => {


        observer.observe(element);


    });


}