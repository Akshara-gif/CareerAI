// ===============================
// CAREERAI SCRIPT
// ===============================


// ===============================
// ASSESSMENT FORM
// ===============================

const assessmentForm = document.querySelector("form");

if (assessmentForm) {

    assessmentForm.addEventListener("submit", async function (event) {

        event.preventDefault();

        const data = {

            education: document.getElementById("education").value,

            skills: document.getElementById("skills").value,

            interests: document.getElementById("interests").value,

            experience: document.getElementById("experience").value,

            location: document.getElementById("location").value,

            careerInterest: document.getElementById("career").value
        };


        try {

            const response = await fetch(
                "https://careerai-1-0tjj.onrender.com/api/recommend",
                {
                    method: "POST",

                    headers: {
                        "Content-Type": "application/json"
                    },

                    body: JSON.stringify(data)
                }
            );


            if (!response.ok) {

                throw new Error("Server error");
            }


            const result = await response.json();


            // Save current result

            localStorage.setItem(
                "careerResult",
                JSON.stringify(result)
            );


            // Save user information

            localStorage.setItem(
                "userData",
                JSON.stringify(data)
            );


            // Save career history

            let history =
                JSON.parse(
                    localStorage.getItem("careerHistory")
                ) || [];


            history.push({

                career: result.career,

                score: result.score,

                date: new Date().toLocaleDateString()
            });


            localStorage.setItem(
                "careerHistory",
                JSON.stringify(history)
            );


            // Go to results page

            window.location.href = "results.html";


        } catch (error) {

            console.error(error);

            alert(
                "Unable to connect to CareerAI server. Make sure Flask is running."
            );
        }

    });
}



// ===============================
// RESULTS PAGE
// ===============================

const savedResult =
    localStorage.getItem("careerResult");


const savedUser =
    localStorage.getItem("userData");


if (savedResult) {

    const result =
        JSON.parse(savedResult);


    // -----------------------------
    // Career
    // -----------------------------

    const careerElement =
        document.getElementById("recommendedCareer");


    if (careerElement) {

        careerElement.textContent =
            result.career;
    }



    // -----------------------------
    // Match Score
    // -----------------------------

    const scoreElement =
        document.getElementById("matchScore");


    if (scoreElement) {

        scoreElement.textContent =
            result.score + "%";
    }



    // -----------------------------
    // Career Description
    // -----------------------------

    const descriptionElement =
        document.getElementById("careerDescription");


    if (descriptionElement) {

        descriptionElement.textContent =
            "A career recommendation based on your skills, interests and goals.";
    }
                // -----------------------------
                // Why This Career Was Recommended
                // -----------------------------

const reasonsElement =
    document.getElementById("recommendationReasons");

if (reasonsElement && savedUser) {

    const user = JSON.parse(savedUser);

    reasonsElement.innerHTML = "";

    const reasons = [];

    // Career interest
    if (user.careerInterest) {

        reasons.push(
            "Your selected career interest was considered by CareerAI."
        );
    }

    // Skills
    if (user.skills) {

        reasons.push(
            "Your current skills were analyzed by the AI career model."
        );
    }

    // Interests
    if (user.interests) {

        reasons.push(
            "Your interests were considered when predicting the career path."
        );
    }

    // Education
    if (user.education) {

        reasons.push(
            "Your educational background was included in the assessment."
        );
    }

    // Experience
    if (user.experience) {

        reasons.push(
            "Your experience level was considered in your career profile."
        );
    }

    // Display reasons
    reasons.forEach(reason => {

        const li =
            document.createElement("li");

        li.textContent = "✓ " + reason;

        reasonsElement.appendChild(li);
    });
}



    // -----------------------------
    // User Skills
    // -----------------------------

    const skillsElement =
        document.getElementById("userSkills");


    if (skillsElement && savedUser) {

        const user =
            JSON.parse(savedUser);


        skillsElement.innerHTML = "";


        const skills =
            user.skills
                .split(",")
                .map(skill => skill.trim())
                .filter(skill => skill !== "");


        skills.forEach(skill => {

            const span =
                document.createElement("span");


            span.textContent =
                skill + " ✓";


            skillsElement.appendChild(span);

        });
    }



    // -----------------------------
    // Skills To Develop
    // -----------------------------

    const developmentElement =
        document.getElementById(
            "developmentSkills"
        );


    if (developmentElement) {

        developmentElement.innerHTML = "";


        result.skillsToDevelop.forEach(
            skill => {

                const li =
                    document.createElement("li");


                li.textContent = skill;


                developmentElement.appendChild(li);

            }
        );
    }



    // -----------------------------
    // Career Roadmap
    // -----------------------------

    const roadmapElement =
        document.getElementById(
            "careerRoadmap"
        );


    if (roadmapElement) {

        roadmapElement.innerHTML = "";


        result.roadmap.forEach(
            (step, index) => {

                const box =
                    document.createElement("span");


                box.textContent = step;


                box.className =
                    "roadmap-step";


                roadmapElement.appendChild(box);


                if (
                    index <
                    result.roadmap.length - 1
                ) {

                    const arrow =
                        document.createElement("span");


                    arrow.textContent = " → ";


                    arrow.className =
                        "roadmap-arrow";


                    roadmapElement.appendChild(
                        arrow
                    );
                }

            }
        );
    }



    // =============================
    // JOB RECOMMENDATIONS
    // =============================

    const jobElement =
        document.getElementById(
            "jobRecommendations"
        );


    if (jobElement) {

        const user =
            savedUser
                ? JSON.parse(savedUser)
                : { location: "Bangalore" };


        const location =
            user.location || "Bangalore";


        let jobs = [];



        // Data Scientist

        if (
            result.career ===
            "Data Scientist"
        ) {

            jobs = [

                {
                    title:
                        "Data Science Intern",

                    skills:
                        "Python, Pandas, SQL, Machine Learning"
                },

                {
                    title:
                        "Junior Data Analyst",

                    skills:
                        "SQL, Python, Excel, Data Visualization"
                },

                {
                    title:
                        "Junior Data Scientist",

                    skills:
                        "Python, Statistics, SQL, Machine Learning"
                },
                {
                     title:
                        "Data Science Trainee",

                    skills:
                        "Python, SQL, Statistics, Data Analysis"
                }

            ];
        }



        // Data Analyst

        else if (
            result.career ===
            "Data Analyst"
        ) {

            jobs = [

                {
                    title:
                        "Data Analyst Intern",

                    skills:
                        "SQL, Excel, Python, Power BI"
                },

                {
                    title:
                        "Junior Data Analyst",

                    skills:
                        "SQL, Excel, Data Visualization"
                },

                {
                    title:
                        "Business Data Analyst",

                    skills:
                        "Excel, SQL, Power BI"
                }

            ];
        }



        // Frontend Developer

        else if (
            result.career ===
            "Frontend Developer"
        ) {

            jobs = [

                {
                    title:
                        "Frontend Developer Intern",

                    skills:
                        "HTML, CSS, JavaScript, React"
                },

                {
                    title:
                        "Junior Web Developer",

                    skills:
                        "HTML, CSS, JavaScript"
                },

                {
                    title:
                        "React Developer Intern",

                    skills:
                        "JavaScript, React, Git"
                }

            ];
        }



        // Backend Developer

        else if (
            result.career ===
            "Backend Developer"
        ) {

            jobs = [

                {
                    title:
                        "Backend Developer Intern",

                    skills:
                        "Python, SQL, REST API"
                },

                {
                    title:
                        "Junior Python Developer",

                    skills:
                        "Python, Django, SQL"
                },

                {
                    title:
                        "Backend Engineering Intern",

                    skills:
                        "Python, APIs, Database"
                }

            ];
        }



        // AI / ML Engineer

        else if (
            result.career ===
            "AI / Machine Learning Engineer"
        ) {

            jobs = [

                {
                    title:
                        "AI / ML Intern",

                    skills:
                        "Python, Machine Learning, Pandas"
                },

                {
                    title:
                        "Machine Learning Intern",

                    skills:
                        "Python, ML, NumPy, Pandas"
                },

                {
                    title:
                        "Junior AI Engineer",

                    skills:
                        "Python, Machine Learning, Deep Learning"
                }

            ];
        }



        // Cloud / DevOps

        else if (
            result.career ===
            "Cloud / DevOps Engineer"
        ) {

            jobs = [

                {
                    title:
                        "Cloud Engineer Intern",

                    skills:
                        "Linux, AWS, Networking"
                },

                {
                    title:
                        "DevOps Intern",

                    skills:
                        "Linux, Docker, CI/CD"
                },

                {
                    title:
                        "Junior Cloud Engineer",

                    skills:
                        "AWS, Linux, Docker"
                }

            ];
        }



        // Cybersecurity

        else if (
            result.career ===
            "Cybersecurity Analyst"
        ) {

            jobs = [

                {
                    title:
                        "Cybersecurity Intern",

                    skills:
                        "Networking, Linux, Security"
                },

                {
                    title:
                        "Junior Security Analyst",

                    skills:
                        "Network Security, Linux"
                },

                {
                    title:
                        "Cybersecurity Trainee",

                    skills:
                        "Ethical Hacking, Networking"
                }

            ];
        }



        // -----------------------------
        // Display Jobs
        // -----------------------------

        jobElement.innerHTML = "";


        jobs.forEach(job => {

            const card =
                document.createElement("div");


            card.className =
                "job-card";


            card.innerHTML = `

                <h3>
                    ${job.title}
                </h3>

                <p>
                    📍 ${location}
                </p>

                <p>
                    Skills: ${job.skills}
                </p>

                <button
                    class="job-button"
                    onclick="searchJobs(
                        '${job.title}',
                        '${location}'
                    )"
                >
                    View Jobs →
                </button>

            `;


            jobElement.appendChild(card);

        });

    }



    // =============================
    // CAREER HISTORY
    // =============================

    const historyElement =
        document.getElementById(
            "careerHistory"
        );


    if (historyElement) {

        const history =
            JSON.parse(
                localStorage.getItem(
                    "careerHistory"
                )
            ) || [];


        historyElement.innerHTML = "";


        if (history.length === 0) {

            historyElement.innerHTML =
                "<p>No previous assessments yet.</p>";

        }

        else {

            history
                .slice()
                .reverse()
                .slice(0,3)
                .forEach(item => {

                    const card =
                        document.createElement(
                            "div"
                        );


                    card.className =
                        "history-item";


                    card.innerHTML = `

                        <h3>
                            ${item.career}
                        </h3>

                        <p>
                            Match: ${item.score}%
                        </p>

                        <p>
                            📅 ${item.date}
                        </p>

                    `;


                    historyElement.appendChild(
                        card
                    );

                });
        }
    }

}



// ===============================
// JOB SEARCH
// ===============================

function searchJobs(
    jobTitle,
    location
) {

    const query =
        encodeURIComponent(
            jobTitle +
            " jobs in " +
            location
        );


    const url =
        "https://www.linkedin.com/jobs/search/?keywords=" +
        query;


    window.open(
        url,
        "_blank"
    );
}
