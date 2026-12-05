
# Hospital Equipment Complaint Triager

## Overview
A CLI-based AI application that converts free-text hospital equipment complaints into structured and validated JSON outputs.

## Features
- Extracts equipment name, urgency, hospital and next action.
- Uses Groq API for LLM-based classification.
- Validates generated responses using Pydantic.
- Retries once when the generated output is invalid.
- Uses prompt versioning (Prompt v1 and Prompt v2).
- Includes basic prompt-injection protection.
- Evaluates performance using 20 sample complaints.
- Generates an accuracy report in CSV format.

## Project Structure

```text
day-5-equipment-triager/
├── data/
│   └── samples.json
├── prompts/
│   ├── prompt_v1.txt
│   └── prompt_v2.txt
├── tests/
├── .env.example
├── .gitignore
├── schemas.py
├── triager.py
├── evaluate.py
├── accuracy.csv
└── README.md
```

## Technologies Used
- Python
- Groq API
- Pydantic
- python-dotenv
- JSON and CSV

## Output Fields
1. equipment
2. urgency
3. hospital
4. next_action

## Running the Project

Run the CLI:

```bash
python triager.py
```

Run the evaluation:

```bash
python evaluate.py
```

## Evaluation Results

- Total samples: 20
- Total fields evaluated: 80
- Correct fields: 62
- Exact-match field accuracy: 77.50%
- Completely correct records: 3

### Field-wise Accuracy

| Field | Accuracy |
|---|---:|
| Equipment | 100% |
| Urgency | 95% |
| Hospital | 100% |
| Next Action | 15% |

Note: Next-action accuracy uses exact text matching. Semantically similar recommendations with different wording may be marked incorrect.

## Prompt Engineering
Two prompt versions were maintained:
- Prompt v1: Initial classification instructions and examples.
- Prompt v2: Improved equipment normalization, urgency definitions, specific action guidance and security instructions.

## Security
The complaint is treated as untrusted input. Instructions embedded in complaints that attempt to override the system's role or output format are ignored.

## Author
Shrinidhi Katti
