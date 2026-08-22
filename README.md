# AI Changemaker Agent for Social Impact

This repository is for the individual assignment in **BCS2143/BIT3203 Artificial Intelligence**, Study Intake 202607.

## Student information

- Student name: Teng Jing Xuan
- Student ID: QIU-202507-008552
- Programme: BIT
- Course code: BIT3203
- GitHub username: jingxuan-qiu

## Project title

AI Tutor for Personalised Learning in Underserved Schools

## Problem summary

Over 250 million children worldwide are out of school, and many more attend overcrowded classrooms with limited access to individualised instruction (UNESCO, 2023). The World Bank reports that learning poverty affects over 70% of children in low-income countries (World Bank, 2022). This project proposes an AI-powered tutoring system that uses A* search with a custom heuristic to find the optimal learning path for each student, adapting difficulty, providing hints, and tracking progress to help students reach 80% mastery. Designed for underserved communities, this low-cost, scalable solution supports SDG 4: Quality Education.

## AI method

A* Search with a custom heuristic (knowledge gap estimation). The heuristic is defined as: `h = max(0, 80 - knowledge) - (correct * 5) + (incorrect * 3) + (hint * 2)`.

## PEAS

- Performance measure: Improvement in student knowledge levels (percentage points gained), number of steps to reach mastery, number of hints used, and overall search efficiency (nodes expanded, time taken).
- Environment: Simulated digital learning environment containing topics, difficulty levels, questions, hints, and learning content. The environment is partially observable, static, sequential, and discrete.
- Actuators: Increase/decrease difficulty, provide hints, display learning content, mark a topic as complete.
- Sensors: Student answers (correct/incorrect), time spent on tasks, hint requests, current difficulty level, accumulated knowledge.

## Installation

```powershell
py -V:3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

**For Mac/Linux users:**
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Running the prototype

```powershell
python src/main.py
```

## Testing

Three test cases are implemented in `src/main.py`:

1. **Beginner Student**: Difficulty 1, knowledge 0
2. **Intermediate Student**: Difficulty 5, knowledge 40
3. **Advanced Student**: Difficulty 8, knowledge 60

To run the tests:
```bash
python src/main.py
```

Results are displayed in the terminal.

**Test Results:**

| Test Case | Path Length | Nodes Expanded | Time | Status |
|-----------|-------------|----------------|------|--------|
| Beginner Student | 12 | 168 | 0.0016s | PASS |
| Intermediate Student | 7 | 75 | 0.0007s | PASS |
| Advanced Student | 3 | 3 | 0.0000s | PASS |

## Repository structure

- `src/` — Python source code (`agent.py`, `main.py`)
- `tests/` — test scripts and test cases
- `data/` — permitted sample or simulated data
- `results/` — outputs, figures and testing evidence
- `docs/` — problem statement, PEAS and Responsible AI notes
- `presentation/` — slides and approved video link
- `DEVELOPMENT_LOG.md` — development decisions and milestones
- `AI_USE_DECLARATION.md` — compulsory AI-use declaration

## Known limitations

- Simulated student responses (not real users)
- Only one topic domain tested
- No integration with actual curriculum or content
- No persistent user data storage
- Limited accessibility features in current prototype

## Submission

Final deadline: **24 August 2026, 12:00 am**.

Submit the private repository URL, final commit SHA and repository ZIP through eQIU. The written report is submitted through Turnitin.

**Final Commit SHA:** 52daf7949a1d76c6c2fb9d395bfd5e8af92f056d