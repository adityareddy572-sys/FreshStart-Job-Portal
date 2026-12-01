function searchJobs() {

    let input = document.getElementById("jobSearch").value.toLowerCase().trim();

    let selectedLocation = document.getElementById("locationFilter").value.toLowerCase();

    let jobCards = document.querySelectorAll(".job-card");

    let found = false;

    jobCards.forEach(function(card) {

        let jobDetails = card.textContent.toLowerCase();

        let matchesText = input === "" || jobDetails.includes(input);

        let matchesLocation = selectedLocation === "" || jobDetails.includes(selectedLocation);

        if (matchesText && matchesLocation) {
            card.style.display = "block";
            found = true;
        } else {
            card.style.display = "none";
        }

    });

    if (!found) {
        alert("No matching jobs found!");
    }
}



 // JOB DETAILS POPUP

document.addEventListener("DOMContentLoaded", function () {

    const modal = document.getElementById("jobDetailsModal");
    const closeButton = document.getElementById("closeJobModal");

    document.addEventListener("click", function (event) {

        const button = event.target.closest(".view-details-btn");

        if (button) {

            const jobCard = button.closest(".job-card");

            if (!jobCard) return;

            const details = jobCard.querySelectorAll("p");

            const title = jobCard.querySelector("h3").textContent.trim();
            const company = details[0].textContent.trim();
            const location = details[1].textContent.replace("Location:", "").trim();
            const experience = details[2].textContent.replace("Experience:", "").trim();
            const jobType = jobCard.querySelector(".job-type").textContent.trim();

            document.getElementById("modalJobTitle").textContent = title;
            document.getElementById("modalCompany").textContent = company;
            document.getElementById("modalLocation").textContent = location;
            document.getElementById("modalExperience").textContent = experience;
            document.getElementById("modalJobType").textContent = jobType;

            document.getElementById("modalJobDescription").textContent =
    jobCard.dataset.description || "No job description available.";

document.getElementById("modalJobSkills").textContent =
    jobCard.dataset.skills || "Skills not specified.";

            // Fill Apply Now form
            document.getElementById("modalApplyTitle").value = title;
            document.getElementById("modalApplyCompany").value = company;
            document.getElementById("modalApplyLocation").value = location;

            modal.style.display = "flex";
        }

    });

    closeButton.addEventListener("click", function () {
        modal.style.display = "none";
    });

    modal.addEventListener("click", function (event) {
        if (event.target === modal) {
            modal.style.display = "none";
        }
    });

});
