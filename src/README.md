# Source Code

Place the core intelligent agent, search, heuristic or CSP implementation here.

## Files

| File | Description |
|------|-------------|
| `agent.py` | Contains the `State` class and `TutorAgent` class. Implements A* search with a custom heuristic for personalised learning path optimisation. |
| `main.py` | Main entry point. Runs the AI Tutor prototype and executes three test cases. |

## agent.py

### State Class

Represents the current state of the student-tutor interaction.

**Attributes:**
- `topic`: current learning topic
- `difficulty`: integer from 1 to 10
- `knowledge_level`: 0 to 100
- `correct_count`: number of correct answers
- `incorrect_count`: number of incorrect answers
- `hint_count`: number of hints used (0 to 3)
- `questions_answered`: total questions answered

**Methods:**
- `is_goal()`: Returns True if knowledge >= 80% and at least 5 questions answered
- `copy()`: Creates a copy of the state

### TutorAgent Class

Implements A* search algorithm with a custom heuristic.

**Methods:**
- `get_actions(state)`: Returns list of possible actions from current state
- `heuristic(state)`: Estimates remaining learning effort
- `transition_model(state, action)`: Applies action and returns new state
- `a_star_search(start_state)`: Runs A* search to find optimal learning path
- `get_statistics()`: Returns search statistics (nodes expanded, time, etc.)

## main.py

Main entry point for the AI Tutor prototype.

**Functions:**
- `run_tutor(student_name, topic, initial_difficulty)`: Runs the tutor for a specific student
- `run_tests()`: Executes three test cases and displays results

### Test Cases

| Test Case | Difficulty | Knowledge | Path Length | Nodes Expanded | Time | Status |
|-----------|------------|-----------|-------------|----------------|------|--------|
| Beginner Student | 1 | 0% | 12 | 168 | 0.0016s | PASS |
| Intermediate Student | 5 | 40% | 7 | 75 | 0.0007s | PASS |
| Advanced Student | 8 | 60% | 3 | 3 | 0.0000s | PASS |

## Running the Code

From the project root directory:

```bash
python src/main.py