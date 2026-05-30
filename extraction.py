import instructor
from openai import OpenAI
from pydantic import BaseModel,Field
from dotenv import load_dotenv
from typing import List
import json
import os
from groq import RateLimitError

# ============================================================
# STEP 1: LOAD ENVIRONMENT VARIABLES
# ------------------------------------------------------------
# Reads variables from .env file.
#
# Example:
# GROQ_API_KEY=your_secret_key_here
#
# After calling load_dotenv(), we can access:
# os.getenv("GROQ_API_KEY")
# ============================================================

load_dotenv()

# ============================================================
# STEP 2: CREATE GROQ CLIENT
# ------------------------------------------------------------
# We create ONE client for the entire script.
#
# BAD:
# Create a new client for every resume.
#
# GOOD:
# Create one client and reuse it.
# ============================================================

groq_client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

client = instructor.from_openai(groq_client)

# ============================================================
# STEP 3: DEFINE PYDANTIC SCHEMAS
# ------------------------------------------------------------
# These schemas define the exact structure we want the LLM
# to return.
#
# Instructor uses these models to:
# - guide extraction
# - validate output
# - convert output into Python objects
# ============================================================

class Project(BaseModel):
    name: str = Field(description="Project name")
    description: str = Field(description="One-line project summary")
    technologies: list[str] = Field(
        description="Technologies, frameworks, tools, and programming languages used"
    )


class Education(BaseModel):
    institution: str
    degree: str
    cgpa: str


class Skills(BaseModel):
    programming_languages: List[str]
    frameworks: List[str]
    databases: List[str]
    cloud_platforms: List[str]
    ml_frameworks: List[str]
    devops_tools: List[str]
    ai_ml_tools: List[str]


class ResumeAttributes(BaseModel):
    full_name: str
    email: str

    education: List[Education]

    skills: Skills

    projects: List[Project]

    certifications: List[str]


# ============================================================
# STEP 4: CREATE OUTPUT FOLDER
# ------------------------------------------------------------
# Creates "extracted" folder if it doesn't already exist.
#
# exist_ok=True prevents errors if folder already exists.
# ============================================================

os.makedirs("extracted", exist_ok=True)

# ============================================================
# STEP 5: PROCESS ALL RESUMES
# ------------------------------------------------------------
# Loop through every .txt file inside resumes/
#
# Example:
#
# resumes/
# ├── resume1.txt
# ├── resume2.txt
# └── resume3.txt
#
# Each resume will be:
# Read -> Extracted -> Saved
# ============================================================

for filename in os.listdir("resumes"):

    # Skip non-text files
    if not filename.endswith(".txt"):
        continue

    print(f"\nProcessing: {filename}")

    # ========================================================
    # READ RESUME
    # ========================================================

    with open(
        f"resumes/{filename}",
        "r",
        encoding="utf-8"
    ) as file:

        resume_text = file.read()

    # ========================================================
    # EXTRACT STRUCTURED DATA USING LLM
    # --------------------------------------------------------
    # Instructor automatically:
    # 1. Generates structured output
    # 2. Validates it against ResumeAttributes
    # 3. Returns a Pydantic object
    # ========================================================
    try:
        resume = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            response_model=ResumeAttributes,
            messages=[
                {
                    "role": "system",
                    "content": (
                        """
You are an expert resume parser.

Extract information from the resume and populate the provided schema.

Rules:
- Use only information explicitly stated in the resume.
- Do not invent or infer missing information.
- Preserve names, organizations, technologies, and job titles accurately.
- Extract all skills mentioned.
- Extract all education entries.
- Extract all work experiences.
- Extract all projects and their technologies.
- If information is unavailable, leave the field empty.
- Return data that strictly conforms to the schema.
"""
                    )
                },
                {
                    "role": "user",
                    "content": resume_text
                }
            ]
        )
    except RateLimitError:
        print("Daily token limit reached. Try again later.")

        # ========================================================
        # CREATE OUTPUT FILE NAME
        # --------------------------------------------------------
        # resume1.txt -> resume1.json
        # resume2.txt -> resume2.json
        # ========================================================

        output_file = filename.replace(
            ".txt",
            ".json"
        )

        # ========================================================
        # SAVE EXTRACTED JSON
        # --------------------------------------------------------
        # resume.model_dump()
        #
        # Converts:
        # ResumeAttributes object
        #
        # into:
        #
        # Python dictionary
        #
        # json.dump() writes that dictionary to disk.
        # ========================================================

        with open(
            f"extracted/{output_file}",
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                resume.model_dump(),
                f,
                indent=4
            )

        print(
            f"Saved to extracted/{output_file}"
        )

# ============================================================
# STEP 6: FINAL SUCCESS MESSAGE
# ============================================================

print("\n================================")
print("All resumes processed successfully.")
print("================================")