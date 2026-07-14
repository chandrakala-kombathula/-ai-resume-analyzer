document.getElementById("analyzeForm").addEventListener("submit", async function (e) {
    e.preventDefault();

    const resumeFile = document.getElementById("resume").files[0];
    const jobDescription = document.getElementById("job_description").value;

    const formData = new FormData();
    formData.append("resume", resumeFile);
    formData.append("job_description", jobDescription);

    const loading = document.getElementById("loading");
    const results = document.getElementById("results");
    const errorBox = document.getElementById("errorBox");
    const submitBtn = document.getElementById("submitBtn");

    results.classList.add("hidden");
    errorBox.classList.add("hidden");
    loading.classList.remove("hidden");
    submitBtn.disabled = true;

    try {
        const response = await fetch("/analyze", {
            method: "POST",
            body: formData,
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Something went wrong");
        }

        renderResults(data);
    } catch (err) {
        errorBox.textContent = err.message;
        errorBox.classList.remove("hidden");
    } finally {
        loading.classList.add("hidden");
        submitBtn.disabled = false;
    }
});

function renderResults(data) {
    const results = document.getElementById("results");
    const scoreCircle = document.getElementById("scoreCircle");
    const matchedSkills = document.getElementById("matchedSkills");
    const missingSkills = document.getElementById("missingSkills");
    const suggestions = document.getElementById("suggestions");

    scoreCircle.textContent = `${data.score}%`;

    matchedSkills.innerHTML = data.matched_skills.length
        ? data.matched_skills.map(s => `<li>${s}</li>`).join("")
        : "<li>None found</li>";

    missingSkills.innerHTML = data.missing_skills.length
        ? data.missing_skills.map(s => `<li>${s}</li>`).join("")
        : "<li>None — great coverage!</li>";

    suggestions.innerHTML = data.suggestions.map(s => `<li>${s}</li>`).join("");

    results.classList.remove("hidden");
}
