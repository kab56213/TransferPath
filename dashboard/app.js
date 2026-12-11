const decisionButton = document.getElementById("decisionButton");
const targetButton = document.getElementById("targetButton");

const decisionMode = document.getElementById("decisionMode");
const targetMode = document.getElementById("targetMode");

const decisionForm = document.getElementById("decisionForm");
const targetForm = document.getElementById("targetForm");

const closeDecision = document.getElementById("closeDecision");
const closeTarget = document.getElementById("closeTarget");

const results = document.getElementById("results");
const resultsContainer = document.getElementById("resultsContainer");


decisionButton.addEventListener("click", function () {
    targetMode.classList.add("hidden");
    results.classList.add("hidden");
    decisionMode.classList.remove("hidden");

    decisionMode.scrollIntoView({
        behavior: "smooth"
    });
});


targetButton.addEventListener("click", function () {
    decisionMode.classList.add("hidden");
    results.classList.add("hidden");
    targetMode.classList.remove("hidden");

    targetMode.scrollIntoView({
        behavior: "smooth"
    });
});


closeDecision.addEventListener("click", function () {
    decisionMode.classList.add("hidden");
});


closeTarget.addEventListener("click", function () {
    targetMode.classList.add("hidden");
});


/* --------------------------------------------------
   DECISION MODE
-------------------------------------------------- */

decisionForm.addEventListener("submit", async function (event) {
    event.preventDefault();

    const profile = {
        gpa: Number(document.getElementById("gpa").value),
        credits: Number(document.getElementById("credits").value),
        major: document.getElementById("major").value,
        state: document.getElementById("state").value,
        budget: Number(document.getElementById("budget").value),
        schoolType: document.getElementById("schoolType").value
    };

    results.querySelector("h2").textContent =
        "Your Transfer Matches";

    showLoading(
        "Analyzing your transfer profile...",
        "TransferPath is comparing schools using cost, outcomes, location, and your preferences."
    );

    try {
        const response = await fetch("/api/recommend", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(profile)
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(
                data.error || "Unable to generate recommendations."
            );
        }

        displayRecommendations(data.results);

    } catch (error) {
        showError(error.message);
    }
});


/* --------------------------------------------------
   TARGET MODE
-------------------------------------------------- */

targetForm.addEventListener("submit", async function (event) {
    event.preventDefault();

    const courseStatuses = {};

    const courseSelects =
        document.querySelectorAll("[data-course]");

    courseSelects.forEach(function (select) {
        courseStatuses[select.dataset.course] =
            select.value;
    });

    const targetProfile = {
        schools: [
            document.getElementById("targetSchool1").value,
            document.getElementById("targetSchool2").value,
            document.getElementById("targetSchool3").value
        ],

        gpa: Number(
            document.getElementById("targetGpa").value
        ),

        credits: Number(
            document.getElementById("targetCredits").value
        ),

        major:
            document.getElementById("targetMajor").value,

        residencyState:
            document.getElementById("residencyState").value,

        budget: Number(
            document.getElementById("targetBudget").value
        ),

        courseStatuses: courseStatuses,

        additionalCoursework:
            document.getElementById("plannedCourses").value
    };

    results.querySelector("h2").textContent =
        "Target School Comparison";

    showLoading(
        "Analyzing your target schools...",
        "TransferPath is comparing costs, outcomes, and your transfer preparation."
    );

    try {
        const response = await fetch("/api/targets", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(targetProfile)
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(
                data.error ||
                "Unable to compare target schools."
            );
        }

        displayTargetResults(
            data.results,
            data.profile
        );

    } catch (error) {
        showError(error.message);
    }
});


/* --------------------------------------------------
   DECISION RESULTS
-------------------------------------------------- */

function displayRecommendations(schools) {
    if (!schools || schools.length === 0) {
        resultsContainer.innerHTML = `
            <div class="mode-card">
                <h3>No matches found</h3>
                <p>
                    Try changing your state,
                    budget, or school type.
                </p>
            </div>
        `;
        return;
    }

    resultsContainer.innerHTML =
        schools.map((school, index) => `
            <div class="result-card">

                <h3>
                    #${index + 1} ${escapeHtml(school.name)}
                </h3>

                <p>
                    <strong>Location:</strong>
                    ${escapeHtml(school.city)}, ${escapeHtml(school.state)}
                </p>

                <p>
                    <strong>TransferPath Value Fit:</strong>
                    ${school.match_score}/100
                </p>

                <p>
                    <strong>Average Net Price:</strong>
                    ${formatMoney(school.net_price)}
                </p>

                <p>
                    <strong>Completion Rate:</strong>
                    ${formatPercent(school.completion_rate)}
                </p>

                <p>
                    <strong>Median Earnings:</strong>
                    ${formatMoney(school.median_earnings_10yr)}
                </p>

                <p>
                    <strong>Median Student Debt:</strong>
                    ${formatMoney(school.median_debt)}
                </p>

            </div>
        `).join("");

    results.scrollIntoView({
        behavior: "smooth"
    });
}


/* --------------------------------------------------
   TARGET RESULTS
-------------------------------------------------- */

function displayTargetResults(schools, profile) {
    if (!schools || schools.length === 0) {
        resultsContainer.innerHTML = `
            <div class="mode-card">
                <h3>No schools found</h3>
                <p>
                    Check the university names
                    and try again.
                </p>
            </div>
        `;
        return;
    }

    resultsContainer.innerHTML =
        schools.map((school) => {

            const readinessHtml =
                buildReadinessHtml(
                    school.readiness
                );

            return `
                <div class="result-card">

                    <h3>${escapeHtml(school.name)}</h3>

                    <div class="result-section">

                        <h4>School Snapshot</h4>

                        <p>
                            <strong>Location:</strong>
                            ${escapeHtml(school.city)}, ${escapeHtml(school.state)}
                        </p>

                        <p>
                            <strong>Estimated Tuition:</strong>
                            ${formatMoney(
                                school.estimated_tuition
                            )}
                        </p>

                        <p>
                            <strong>Average Net Price:</strong>
                            ${formatMoney(
                                school.net_price
                            )}
                        </p>

                        <p>
                            <strong>Affordability:</strong>
                            ${escapeHtml(school.affordability)}
                        </p>

                        <p>
                            <strong>Admission Rate:</strong>
                            ${formatPercent(
                                school.admission_rate
                            )}
                        </p>

                        <p>
                            <strong>Completion Rate:</strong>
                            ${formatPercent(
                                school.completion_rate
                            )}
                        </p>

                        <p>
                            <strong>Median Earnings:</strong>
                            ${formatMoney(
                                school.median_earnings_10yr
                            )}
                        </p>

                        <p>
                            <strong>Median Student Debt:</strong>
                            ${formatMoney(
                                school.median_debt
                            )}
                        </p>

                    </div>

                    <div class="result-section">

                        <h4>Your Profile</h4>

                        <p>
                            <strong>GPA:</strong>
                            ${escapeHtml(profile.gpa)}
                        </p>

                        <p>
                            <strong>Completed Credits:</strong>
                            ${escapeHtml(profile.credits)}
                        </p>

                        <p>
                            <strong>Intended Field:</strong>
                            ${escapeHtml(formatField(profile.major))}
                        </p>

                        <p>
                            <strong>State of Residence:</strong>
                            ${escapeHtml(profile.residency_state || "Not specified")}
                        </p>

                        <p>
                            <strong>Budget:</strong>
                            ${
                                profile.budget
                                    ? formatMoney(profile.budget)
                                    : "Not specified"
                            }
                        </p>

                    </div>

                    ${readinessHtml}

                </div>
            `;
        }).join("");

    results.scrollIntoView({
        behavior: "smooth"
    });
}


/* --------------------------------------------------
   READINESS
-------------------------------------------------- */

function buildReadinessHtml(readiness) {
    if (!readiness) {
        return `
            <div class="readiness-box">
                <h4>Transfer Readiness</h4>
                <p>Transfer requirements are not available yet.</p>
            </div>
        `;
    }

    if (!readiness.available) {
        return `
            <div class="readiness-box">
                <h4>Transfer Readiness</h4>

                ${
                    readiness.program
                        ? `<p><strong>Program:</strong> ${escapeHtml(readiness.program)}</p>`
                        : ""
                }

                <p>${escapeHtml(readiness.message)}</p>
            </div>
        `;
    }

    const completed =
        buildCourseList(
            readiness.completed,
            "No completed requirements identified."
        );

    const inProgress =
        buildCourseList(
            readiness.in_progress,
            "None in progress."
        );

    const planned =
        buildCourseList(
            readiness.planned,
            "None planned."
        );

    const missing =
        buildCourseList(
            readiness.missing,
            "No missing requirements identified."
        );

    return `
        <div class="readiness-box">

            <h4>Transfer Readiness</h4>

            <p>
                <strong>Program:</strong>
                ${escapeHtml(readiness.program)}
            </p>

            <p>
                <strong>Completed:</strong>
                ${readiness.completed_count}
                of
                ${readiness.total_required}
            </p>

            <p>
                <strong>Completed Readiness:</strong>
                ${readiness.readiness_percent}%
            </p>

            <p>
                <strong>Requirements Accounted For:</strong>
                ${readiness.accounted_for_count}
                of
                ${readiness.total_required}
            </p>

            <h4>Completed</h4>
            <ul class="status-complete">
                ${completed}
            </ul>

            <h4>In Progress</h4>
            <ul class="status-in-progress">
                ${inProgress}
            </ul>

            <h4>Planned</h4>
            <ul class="status-planned">
                ${planned}
            </ul>

            <h4>Not Taken / Missing</h4>
            <ul class="status-missing">
                ${missing}
            </ul>

            ${
                readiness.note
                    ? `
                        <p>
                            <strong>Note:</strong>
                            ${escapeHtml(readiness.note)}
                        </p>
                    `
                    : ""
            }

        </div>
    `;
}


function buildCourseList(courses, fallbackText) {
    if (!courses || courses.length === 0) {
        return `<li>${fallbackText}</li>`;
    }

    return courses
        .map(course => `<li>${escapeHtml(course.name)}</li>`)
        .join("");
}


/* --------------------------------------------------
   HELPERS
-------------------------------------------------- */

function showLoading(title, message) {
    results.classList.remove("hidden");

    resultsContainer.innerHTML = `
        <div class="loading-card">
            <h3>${escapeHtml(title)}</h3>
            <p>${escapeHtml(message)}</p>
        </div>
    `;
}


function showError(message) {
    results.classList.remove("hidden");

    resultsContainer.innerHTML = `
        <div class="mode-card">
            <h3>Something went wrong</h3>
            <p>${escapeHtml(message)}</p>
        </div>
    `;
}


function formatMoney(value) {
    if (
        value === null ||
        value === undefined
    ) {
        return "Not available";
    }

    return "$" + Number(value).toLocaleString();
}


function formatPercent(value) {
    if (
        value === null ||
        value === undefined
    ) {
        return "Not available";
    }

    return (
        Number(value) * 100
    ).toFixed(1) + "%";
}


function formatField(value) {
    if (!value) {
        return "Not specified";
    }

    return value
        .split("-")
        .map(word =>
            word.charAt(0).toUpperCase() +
            word.slice(1)
        )
        .join(" ");
}
function escapeHtml(value) {
    return String(value ?? "Not available").replace(/[&<>"']/g, char => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[char]));
}
