document.addEventListener("DOMContentLoaded", function () {

    console.log("PayEase Dashboard Loaded Successfully!");

    // Add Employee button
    const addEmployeeBtn = document.getElementById("addEmployee");

    if (addEmployeeBtn) {
        addEmployeeBtn.addEventListener("click", function () {
            alert("Add Employee feature selected!");
        });
    }

});