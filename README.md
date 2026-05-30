# ResumeEvalBench: LLM Extraction Evaluation Pipeline

## Overview

ResumeEvalBench is a benchmarking and evaluation pipeline designed to measure the quality of resume information extraction prompts.

Unlike resume ranking or job-description matching systems, this project focuses on evaluating how accurately an LLM extracts structured resume data by comparing the model's extracted JSON output against an expected JSON schema.

The project started as a simple resume extraction pipeline that processed a single resume. While extraction itself was implemented quickly, most of the development effort went into building a reliable evaluation framework capable of validating outputs, handling schema failures, benchmarking prompt versions, and measuring extraction accuracy consistently.

Over multiple iterations, the system evolved into a benchmark-driven evaluation pipeline capable of processing multiple resumes, validating structured outputs, recovering from failures, and tracking improvements across prompt versions.

---

## Problem Statement

When building extraction systems with LLMs, it is difficult to answer a simple question:

**"Is my prompt actually improving extraction quality?"**

Common challenges include:

* Inconsistent model outputs
* Missing fields in extracted JSON
* Invalid JSON structures
* Schema violations
* Lack of objective evaluation metrics
* Difficulty comparing prompt versions

The goal of this project was to build a framework that could:

1. Extract structured resume information using LLMs
2. Compare extracted JSON against expected JSON
3. Measure extraction accuracy consistently
4. Handle malformed outputs gracefully
5. Benchmark prompt improvements over time

---

## Project Evolution

### Phase 1: Resume Extraction

The project began with a resume extraction pipeline using LLMs and Pydantic schemas.

Extracted fields included:

* Personal Information
* Education
* Skills
* Projects
* Experience
* Certifications

The extraction pipeline was implemented quickly and produced usable structured outputs.

---

### Phase 2: Single Resume Evaluation

Once extraction was working, the next challenge was evaluating extraction quality.

The initial approach involved:

* Running extraction on a resume
* Comparing extracted JSON with expected JSON
* Measuring field-level correctness

This phase revealed several issues:

* Missing fields
* Incorrect field mappings
* Hallucinated values
* Inconsistent formatting
* Schema mismatches

---

### Phase 3: Multi-Resume Benchmarking

The pipeline was extended from evaluating a single resume to processing multiple benchmark samples automatically.

Improvements included:

* Batch processing
* Resume iteration loops
* Automated evaluation runs
* Aggregate accuracy reporting

This made prompt testing significantly faster and more repeatable.

---

### Phase 4: Structured Output Reliability

A major portion of development time was spent improving output reliability.

#### Schema Validation Failures

Model responses frequently violated expected schemas.

Examples:

* Missing required fields
* Incorrect data types
* Partial JSON responses
* Invalid nesting structures

#### Pydantic Validation Errors

This phase introduced deeper usage of:

* Field validation
* Optional fields
* Default values
* Nested models
* Type enforcement

#### JSON Parsing Failures

Common issues included:

* Invalid JSON formatting
* Missing commas
* Truncated responses
* Unexpected fields

These failures became some of the most important learning points during development.

---

### Phase 5: Fallback Architecture

To improve robustness, multiple fallback mechanisms were introduced.

Implemented safeguards included:

* Retry logic
* Output validation
* Schema correction
* Default value handling
* Error recovery paths

These improvements significantly reduced evaluation failures and improved benchmark consistency.

---

### Phase 6: Benchmarking

A benchmark suite of 20 AI-generated expected resume outputs was created.

Although relatively small, it provides a repeatable framework for testing extraction quality.

The benchmark is used to:

* Compare prompt versions
* Validate schema changes
* Measure extraction accuracy
* Identify edge cases
* Track improvements over time

---

## Accuracy Improvements

Initial benchmark accuracy:

**~80%**

After multiple iterations involving:

* Schema redesign
* Better field definitions
* Broader schema coverage
* Prompt refinement
* Improved validation logic
* Fallback mechanisms
* Reduced extraction inconsistencies

Final benchmark accuracy:

**~95%**

While the benchmark size remains limited, the improvements demonstrate significantly better extraction consistency and reliability.

---

## Repository Structure

```text
ResumeEvalBench/
│
├── resumes/              # Input resume files
├── expected/             # Expected JSON outputs
├── extracted/            # Model-generated outputs
├── extraction.py         # Resume extraction pipeline
├── evaluate.py           # Evaluation and benchmarking
├── schemas.py            # Pydantic schemas
├── requirements.txt      # Project dependencies
└── README.md
```

---

## Tech Stack

### Core Technologies

* Python
* Pydantic
* OpenAI / Groq Compatible APIs
* JSON Structured Outputs

### Key Concepts

* Prompt Engineering
* Schema Validation
* Structured Extraction
* Benchmark Testing
* Output Evaluation
* Error Recovery

---

## How to Run This Project in VS Code

### 1. Clone the Repository

Open a terminal in VS Code and run:

```bash
git clone https://github.com/VirensinIITBHU/ResumeEvalBench-LLM-Extraction-Evaluation-Pipeline.git
cd ResumeEvalBench-LLM-Extraction-Evaluation-Pipeline
```

---

### 2. Create a Virtual Environment

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

Linux / macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Configure API Keys

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_api_key_here
OPENAI_API_KEY=your_api_key_here
```

Use whichever provider your implementation supports.

---

### 5. Open the Project in VS Code

```bash
code .
```

Then:

* Open the Command Palette (`Ctrl + Shift + P`)
* Select **Python: Select Interpreter**
* Choose the interpreter from `.venv`

---

### 6. Run Resume Extraction

```bash
python extraction.py
```

This generates structured JSON outputs from resumes using the configured LLM.

---

### 7. Run Benchmark Evaluation

```bash
python evaluate.py
```

The evaluation script compares extracted outputs against expected benchmark outputs and calculates extraction accuracy.

---

## Example

### Sample Resume Input

```text
John Doe
Software Engineer

Skills:
Python, SQL, Machine Learning

Education:
B.Tech Computer Science

Experience:
Software Engineer at ABC Corp
```

### Expected Structured Output

```json
{
  "name": "John Doe",
  "skills": [
    "Python",
    "SQL",
    "Machine Learning"
  ],
  "education": [
    {
      "degree": "B.Tech Computer Science"
    }
  ],
  "experience": [
    {
      "role": "Software Engineer",
      "company": "ABC Corp"
    }
  ]
}
```

### Example Evaluation Output

```text
Resume1.json  100%
Resume2.json   95%
Resume3.json   90%
Resume4.json  100%

Average Accuracy: 96.25%
```

---

## Key Learnings

This project taught that building the extraction pipeline is often the easy part.

The real challenge lies in evaluating and validating LLM outputs reliably.

Major learnings include:

* Structured outputs are essential for reliable extraction systems.
* Prompt quality directly impacts extraction accuracy.
* Small schema changes can significantly improve results.
* Validation layers are critical when working with LLM-generated JSON.
* Benchmarking is necessary to measure actual improvements.
* Fallback systems are often more important than the initial model call.
* Pydantic validation can prevent many downstream failures.

Most importantly, the project highlighted that improving an extraction system from "works sometimes" to "works reliably" requires extensive testing, validation, benchmarking, and debugging.

---

## Results

✅ Structured resume extraction

✅ Automated benchmark evaluation

✅ Multi-resume batch processing

✅ Schema-validated outputs

✅ Robust fallback handling

✅ Benchmark-driven prompt development

✅ Accuracy improvement from ~80% to ~95%

✅ Reliable extraction quality measurement

---

## Future Improvements

* Expand benchmark suite beyond 20 samples
* Add automated field-level scoring metrics
* Introduce semantic similarity evaluation
* Support multiple resume formats
* Build benchmark reporting dashboards
* Add regression testing for prompt updates
* Compare multiple LLMs on the same benchmark
* Create larger human-verified benchmark datasets

---

## Author

Built as a practical exploration of LLM extraction evaluation, focusing on prompt benchmarking, structured outputs, schema validation, error handling, and iterative accuracy improvement.

The project demonstrates real-world AI engineering concepts including prompt evaluation, structured data extraction, schema enforcement, benchmarking methodology, and reliability-focused system design.
