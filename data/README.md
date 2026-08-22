# Data

Use only permitted, anonymised, simulated or appropriately licensed data.

## Data Description

This project uses **simulated student data** to test the AI Tutor prototype. No real student data is used, stored, or collected.

### Simulated Data

The AI Tutor prototype generates simulated student responses based on the following parameters:

| Parameter | Description | Range |
|-----------|-------------|-------|
| Topic | Learning subject (e.g., Basic Math, Algebra, Calculus) | String |
| Difficulty | Current difficulty level | 1 to 10 |
| Knowledge Level | Student's current knowledge percentage | 0% to 100% |
| Correct Answers | Number of correct answers in current session | Integer |
| Incorrect Answers | Number of incorrect answers in current session | Integer |
| Hints Used | Number of hints requested | 0 to 3 |
| Questions Answered | Total questions answered in current session | Integer |

### Transition Model Probabilities

The simulated student responses are generated using the following probabilities:

| Action | Correct Probability | Knowledge Change |
|--------|---------------------|------------------|
| Increase Difficulty | 70% | +10 to 15 on correct, -5 on incorrect |
| Decrease Difficulty | 90% | +15 on correct, -3 on incorrect |
| Provide Hint | 60% | +5 on correct |
| Display Content | 100% | +2 (always helps a little) |

## Privacy and Ethics

- No personal data is stored in the current implementation.
- All data is simulated and does not represent real individuals.
- Future versions using real student data will implement anonymised identifiers.
- Data collection will comply with relevant data protection laws.

## File Format

Simulated data is generated programmatically in `src/agent.py` and `src/main.py`. No external data files are required for the prototype to run.