document.addEventListener("DOMContentLoaded", function () {

    console.log("AI Clone frontend loaded successfully.");

    const sidebarToggle = document.getElementById("sidebarToggle");
    const sidebar = document.getElementById("sidebar");

    if (sidebarToggle && sidebar) {

        sidebarToggle.addEventListener("click", function () {

            sidebar.classList.toggle("show");

        });

    }

});