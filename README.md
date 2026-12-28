# NovaDesk – Support Knowledge Assistant

A Python-based customer support knowledge assistant that helps users find solutions to common issues using a structured knowledge base.

## Project Overview

NovaDesk is a rule-based customer support assistant developed using Python. It identifies customer questions through keyword matching and provides relevant support information from a CSV knowledge base.

The project includes both a command-line interface and a desktop graphical user interface built with Tkinter.

## Features

- Answers common customer support questions.
- Keyword-based intent identification.
- CSV-based knowledge base.
- Desktop GUI using Tkinter.
- Command-line interface.
- Human support fallback for unknown questions.
- Automated test cases.

## Technologies Used

- Python 3.13
- Tkinter
- CSV
- Git and GitHub

## Project Structure

```text
Support_Knowledge_Assistant/
│
├── app.py
├── gui_app.py
├── run_gui.ps1
├── knowledge_base.csv
├── intents.csv
├── test_cases.csv
├── test_assistant.py
├── README.md
├── .gitignore
└── screenshots/
```

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/nivethithasiva2006/Support-Knowledge-Assistant.git
```

### 2. Navigate to the project folder

```bash
cd Support-Knowledge-Assistant
```

### 3. Run the command-line application

```bash
python app.py
```

### 4. Run the desktop application

On Windows, open PowerShell in the project folder and run:

```powershell
.\run_gui.ps1
```

### 5. Run automated tests

```bash
python test_assistant.py
```

## Supported Customer Issues

- Login problems
- Password reset
- Account registration
- Billing questions
- Refund requests
- Subscription upgrades
- Subscription cancellation
- Technical issues
- Human support requests

## Testing

The project includes 10 test cases covering supported customer intents and unknown questions.

## Project Limitations

- Uses keyword matching rather than machine learning or advanced NLP.
- Uses a local CSV knowledge base.
- Does not connect to a live customer support platform.

## Future Improvements

- Integrate NLP for better intent recognition.
- Add a web-based interface.
- Connect to a database.
- Add conversation history.
- Integrate with a live customer support system.

## Author

**Nivethitha**

GitHub: [nivethithasiva2006](https://github.com/nivethithasiva2006)
## Phase 3 – Model Integration

### Model Used
TF-IDF (Term Frequency–Inverse Document Frequency) with cosine similarity.

### How It Works
- Loads support articles from knowledge_base.csv.
- Converts article intents and keywords into TF-IDF vectors.
- Compares customer questions with the knowledge base.
- Returns the most relevant support answer.
- Uses a human-support fallback when similarity is below 0.15.

### Technologies
- Python 3.13
- Scikit-learn
- TF-IDF
- Cosine Similarity
- Tkinter
- CSV

### Validation Results
- Original automated tests: 10/10 passed.
- Model integration tests: 6/6 passed.
- GUI tested with five sample questions.

### Documentation
- DECISIONS.md – Model selection, assumptions and technical decisions.
- LIMITATIONS.md – Model limitations and future improvements.
- Screenshots/ – Evidence of model integration and testing.

### Limitations
This is a local retrieval-based assistant, not a generative AI chatbot. Its similarity score is not a probability of correctness.

## Phase 4 – Grounded Response Evaluation

### Objective
Evaluate whether the assistant's responses are supported by the approved knowledge base.

### Implementation
- Created grounding_evaluator.py.
- Verified that returned KB IDs exist in the knowledge base.
- Checked whether responses exactly match approved answers.
- Identified unsupported responses.
- Added safe fallback handling for unknown questions.

### Evaluation Results
- Original assistant tests: 10/10 passed.
- TF-IDF model tests: 6/6 passed.
- Grounding evaluator tests: 4/4 passed.
- Total automated tests: 20/20 passed.

### Demonstration
The evaluator was demonstrated using four customer questions:
- Password reset – GROUNDED.
- Refund – GROUNDED.
- Subscription upgrade – GROUNDED.
- Weather question – SAFE_FALLBACK.

### Documentation
- GROUNDING_DECISIONS.md
- GROUNDING_LIMITATIONS.md

### Limitations
The evaluator uses exact answer matching. It does not evaluate semantic equivalence or independently verify the factual accuracy of knowledge-base articles.
