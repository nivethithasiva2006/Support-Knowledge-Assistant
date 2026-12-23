# NovaDesk Support Knowledge Assistant

## 1. Project Overview

The NovaDesk Support Knowledge Assistant is a beginner-friendly Python project that helps customers find answers to common SaaS support questions.

It uses a knowledge base stored in a CSV file and matches customer questions against predefined keywords.

## 2. Project Objectives

- Define common customer support intents.
- Create a structured knowledge base.
- Match customer questions to relevant support answers.
- Provide a fallback response when no intent is recognised.
- Validate the application using automated test cases.

## 3. Project Files

| File | Purpose |
|---|---|
| app.py | Runs the support assistant |
| knowledge_base.csv | Stores support articles, keywords and answers |
| intents.csv | Defines the supported customer intents |
| test_cases.csv | Stores test questions and expected results |
| test_assistant.py | Runs automated validation tests |
| README.md | Documents the project |

## 4. Requirements

- Windows
- Python 3.13 or compatible Python version
- Python standard library

No external Python packages are required.

## 5. How to Run the Assistant

Open PowerShell in the project folder.

Activate the virtual environment:

    .\.venv\Scripts\Activate.ps1

Run the application:

    python app.py

Enter a customer support question when prompted.

To close the application, type:

    exit

## 6. How to Run Automated Tests

Run:

    python test_assistant.py

The test script compares the detected intent against the expected intent for each test case.

## 7. Validation Results

The project includes 10 test cases covering:

- Login
- Password Reset
- Registration
- Billing
- Refund
- Subscription Upgrade
- Cancellation
- Technical Issue
- Human Support
- Unknown questions

Latest test execution:

- Total tests: 10
- Passed: 10
- Failed: 0
- Result: ALL TESTS PASSED

## 8. Design Decisions and Assumptions

- The project uses CSV files so the knowledge base can be maintained without a database.
- Python's built-in csv module is used to avoid external dependencies.
- Each support article has a unique knowledge base ID and intent ID.
- Keywords are separated using the pipe character.
- The first matching knowledge base article determines the response.
- Questions without a matching keyword are classified as Unknown.
- The knowledge base uses fictional NovaDesk support information.
- No real customer information or production company data is used.

## 9. Limitations

- The assistant uses keyword matching rather than artificial intelligence or natural language processing.
- It may not understand questions phrased in unexpected ways.
- It does not connect to a live customer support system.
- It does not access customer accounts or process payments.
- Refund eligibility must be reviewed by a human support team.
- The first matching article is selected if multiple keywords match.

## 10. Future Improvements

- Add a graphical interface using Streamlit.
- Improve matching using natural language processing.
- Add more support articles and test cases.
- Record unanswered questions for review.
- Connect to an approved support platform.

## 11. Project Status

The command-line application is operational, and the automated test suite has passed all 10 test cases.
