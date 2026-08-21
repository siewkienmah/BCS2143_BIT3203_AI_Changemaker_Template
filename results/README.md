# Results

Store sample outputs, figures, metrics and test evidence here.

## Test Output

When running `python src/main.py`, the following output is produced:

```
============================================================
AI TUTOR FOR PERSONALISED LEARNING
============================================================
Student: Student
Topic: Basic Math
Initial Difficulty: 1/10
============================================================

Searching for optimal learning path...
Initial heuristic: 80.0

Optimal learning path found!

Path length: 15 steps

Learning Path:
----------------------------------------
START: Topic='Basic Math', Difficulty=1
Step 1: provide_hint
   -> Difficulty: 1
   -> Knowledge: 5%
   -> Correct: 1, Incorrect: 0
   -> Hints used: 1
Step 2: increase_difficulty
   -> Difficulty: 2
   -> Knowledge: 15%
   -> Correct: 2, Incorrect: 0
   -> Hints used: 1
Step 3: decrease_difficulty
   -> Difficulty: 1
   -> Knowledge: 30%
   -> Correct: 3, Incorrect: 0
   -> Hints used: 1
Step 4: increase_difficulty
   -> Difficulty: 2
   -> Knowledge: 40%
   -> Correct: 4, Incorrect: 0
   -> Hints used: 1
Step 5: increase_difficulty
   -> Difficulty: 3
   -> Knowledge: 50%
   -> Correct: 5, Incorrect: 0
   -> Hints used: 1
Step 6: display_content
   -> Difficulty: 3
   -> Knowledge: 52%
   -> Correct: 5, Incorrect: 0
   -> Hints used: 1
Step 7: display_content
   -> Difficulty: 3
   -> Knowledge: 54%
   -> Correct: 5, Incorrect: 0
   -> Hints used: 1
Step 8: display_content
   -> Difficulty: 3
   -> Knowledge: 56%
   -> Correct: 5, Incorrect: 0
   -> Hints used: 1
Step 9: increase_difficulty
   -> Difficulty: 4
   -> Knowledge: 66%
   -> Correct: 6, Incorrect: 0
   -> Hints used: 1
Step 10: increase_difficulty
   -> Difficulty: 5
   -> Knowledge: 76%
   -> Correct: 7, Incorrect: 0
   -> Hints used: 1
Step 11: display_content
   -> Difficulty: 5
   -> Knowledge: 78%
   -> Correct: 7, Incorrect: 0
   -> Hints used: 1
Step 12: increase_difficulty
   -> Difficulty: 6
   -> Knowledge: 73%
   -> Correct: 7, Incorrect: 1
   -> Hints used: 1
Step 13: increase_difficulty
   -> Difficulty: 7
   -> Knowledge: 83%
   -> Correct: 8, Incorrect: 1
   -> Hints used: 1
Step 14: display_content
   -> Difficulty: 7
   -> Knowledge: 85%
   -> Correct: 8, Incorrect: 1
   -> Hints used: 1

Statistics:
----------------------------------------
Nodes expanded: 303
Search time: 0.0022 seconds
Final knowledge level: 85%
Questions answered: 5
Hints used: 1

============================================================
RUNNING TEST CASES
============================================================

Test 1: Beginner Student, Easy Topic
----------------------------------------

Test 2: Intermediate Student, Medium Topic
----------------------------------------

Test 3: Advanced Student, Review Topic
----------------------------------------

============================================================
TEST SUMMARY
============================================================
Beginner Student: PASS
    Path length: 12
    Nodes expanded: 168
    Time: 0.0016s
Intermediate Student: PASS
    Path length: 7
    Nodes expanded: 75
    Time: 0.0007s
Advanced Student: PASS
    Path length: 3
    Nodes expanded: 3
    Time: 0.0000s
```

## Summary of Results

| Test Case | Path Length | Nodes Expanded | Time | Status |
|-----------|-------------|----------------|------|--------|
| Beginner Student | 12 | 168 | 0.0016s | PASS |
| Intermediate Student | 7 | 75 | 0.0007s | PASS |
| Advanced Student | 3 | 3 | 0.0000s | PASS |

**Overall Status:** All tests passed

The agent successfully adapts to different starting levels and finds efficient paths to mastery in all cases. The search time is consistently under 2 milliseconds, demonstrating the efficiency of the A* algorithm with the custom heuristic.

## Performance Metrics

| Metric | Value |
|--------|-------|
| Average Path Length | 7.3 steps |
| Total Nodes Expanded (all tests) | 246 |
| Total Search Time | 0.0023s |
| Success Rate | 100% |