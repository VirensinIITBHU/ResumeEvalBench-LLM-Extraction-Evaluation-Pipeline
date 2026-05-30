
import os
import json


# ============================================================
# FUNCTION: EVALUATE ONE RESUME
# ------------------------------------------------------------
# Takes:
#   expected  -> Ground truth JSON
#   extracted -> LLM extracted JSON
#
# Returns:
#   score out of 100
#
# Scoring:
#   Name            10
#   Email           10
#   Education       20
#   Skills          30
#   Projects        20
#   Certifications  10
# ============================================================

def evaluate_resume(expected, extracted, filename):

    score = 0

    # ========================================================
    # NAME (10)
    # --------------------------------------------------------
    # Exact match required.
    # ========================================================

    if expected["full_name"] == extracted["full_name"]:
        score += 10

    # ========================================================
    # EMAIL (10)
    # --------------------------------------------------------
    # Exact match required.
    # ========================================================

    if expected["email"] == extracted["email"]:
        score += 10

    # ========================================================
    # EDUCATION (20)
    # --------------------------------------------------------
    # Exact comparison of education list.
    # ========================================================

    if expected["education"] == extracted["education"]:
        score += 20

    # ========================================================
    # SKILLS (30)
    # --------------------------------------------------------
    # We don't require exact ordering.
    #
    # Convert all skills from all categories into sets.
    #
    # Example:
    # Python
    # SQL
    # React
    #
    # Then calculate overlap percentage.
    # ========================================================

    skill_score = 0

    expected_skills = set()
    extracted_skills = set()

    for category in expected["skills"]:
        expected_skills.update(
            expected["skills"][category]
        )

    for category in extracted["skills"]:
        extracted_skills.update(
            extracted["skills"][category]
        )

    if len(expected_skills) > 0:

        skill_overlap = len(
            expected_skills.intersection(
                extracted_skills
            )
        )

        skill_score = (
            skill_overlap /
            len(expected_skills)
        ) * 30

    score += skill_score

    # ========================================================
    # PROJECTS (20)
    # --------------------------------------------------------
    # Extract only project names.
    #
    # IMPORTANT:
    # Uses .get() to prevent KeyError crashes.
    #
    # Example:
    # {
    #     "project_name": "ATS Parser"
    # }
    #
    # If project_name is missing,
    # we print a warning instead of crashing.
    # ========================================================

    project_score = 0

    expected_projects = set()

    for project in expected["projects"]:

        project_name = project.get(
            "project_name"
        )

        if project_name:

            expected_projects.add(
                project_name
            )

        else:

            print(
                f"⚠ Missing project_name in expected file: {filename}"
            )

            print(project)

    extracted_projects = set()

    for project in extracted["projects"]:

        project_name = project.get(
            "project_name"
        )

        if project_name:

            extracted_projects.add(
                project_name
            )

        else:

            print(
                f"⚠ Missing project_name in extracted file: {filename}"
            )

            print(project)

    if len(expected_projects) > 0:

        project_overlap = len(
            expected_projects.intersection(
                extracted_projects
            )
        )

        project_score = (
            project_overlap /
            len(expected_projects)
        ) * 20

    score += project_score

    # ========================================================
    # CERTIFICATIONS (10)
    # --------------------------------------------------------
    # Compare certification overlap.
    # ========================================================

    cert_score = 0

    expected_certs = set(
        expected["certifications"]
    )

    extracted_certs = set(
        extracted["certifications"]
    )

    if len(expected_certs) > 0:

        cert_overlap = len(
            expected_certs.intersection(
                extracted_certs
            )
        )

        cert_score = (
            cert_overlap /
            len(expected_certs)
        ) * 10

    score += cert_score

    return score


# ============================================================
# MAIN EVALUATION LOOP
# ------------------------------------------------------------
# Goes through every file inside:
#
# expected/
#
# Finds matching file inside:
#
# extracted/
#
# Calculates score.
# ============================================================

total_score = 0
resume_count = 0

print("\n========== RESULTS ==========\n")

for filename in os.listdir("expected"):

    if not filename.endswith(".json"):
        continue

    expected_path = os.path.join(
        "expected",
        filename
    )

    extracted_path = os.path.join(
        "extracted",
        filename
    )

    # ========================================================
    # Check if extracted file exists
    # ========================================================

    if not os.path.exists(
        extracted_path
    ):

        print(
            f"❌ Missing extracted file: {filename}"
        )

        continue

    # ========================================================
    # Load expected JSON
    # ========================================================

    with open(
        expected_path,
        "r",
        encoding="utf-8"
    ) as f:

        expected = json.load(f)

    # ========================================================
    # Load extracted JSON
    # ========================================================

    with open(
        extracted_path,
        "r",
        encoding="utf-8"
    ) as f:

        extracted = json.load(f)

    # ========================================================
    # Evaluate
    # ========================================================

    try:

        score = evaluate_resume(
            expected,
            extracted,
            filename
        )

        print(
            f"{filename:<20} {score:.2f}%"
        )

        total_score += score
        resume_count += 1

    except Exception as e:

        print(
            f"❌ Error evaluating {filename}"
        )

        print(e)

        continue


# ============================================================
# FINAL REPORT
# ============================================================

print("\n=============================")

if resume_count > 0:

    average_accuracy = (
        total_score /
        resume_count
    )

    print(
        f"Average Accuracy: {average_accuracy:.2f}%"
    )

else:

    print(
        "No resumes evaluated."
    )

print("=============================")
