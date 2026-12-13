// mouse hovering over buttons in navbar
document.addEventListener("DOMContentLoaded", function () {
    var links = document.querySelectorAll(".nav-link");

    for (var i = 0; i < links.length; i++) {
        links[i].addEventListener("mouseenter", function () {
            this.classList.add("highlight");
        });
        links[i].addEventListener("mouseleave", function () {
            this.classList.remove("highlight");
        });
    }
});
