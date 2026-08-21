# Tests

## Test Cases

Three test cases were designed to evaluate the AI Tutor prototype. Each test simulates a different student starting level.

---

### Test Case 1: Beginner Student

**Description:** A novice student starting with no prior knowledge and easy difficulty.

| Parameter | Value |
|-----------|-------|
| Topic | Basic Math |
| Difficulty | 1 |
| Knowledge Level | 0% |
| Correct Answers | 0 |
| Incorrect Answers | 0 |
| Hints Used | 0 |

**Expected Outcome:** The agent should find a learning path to reach 80% mastery within a reasonable number of steps.

**Actual Outcome:**

| Metric | Result |
|--------|--------|
| Path Length | 12 steps |
| Nodes Expanded | 168 |
| Search Time | 0.0016s |
| Final Knowledge | 85% |
| Status | PASS |

---

### Test Case 2: Intermediate Student

**Description:** A student with some prior knowledge starting at medium difficulty.

| Parameter | Value |
|-----------|-------|
| Topic | Algebra |
| Difficulty | 5 |
| Knowledge Level | 40% |
| Correct Answers | 2 |
| Incorrect Answers | 0 |
| Hints Used | 0 |

**Expected Outcome:** The agent should find a shorter learning path compared to the beginner student.

**Actual Outcome:**

| Metric | Result |
|--------|--------|
| Path Length | 7 steps |
| Nodes Expanded | 75 |
| Search Time | 0.0007s |
| Final Knowledge | 82% |
| Status | PASS |

---

### Test Case 3: Advanced Student

**Description:** A student with high prior knowledge starting at advanced difficulty.

| Parameter | Value |
|-----------|-------|
| Topic | Calculus |
| Difficulty | 8 |
| Knowledge Level | 60% |
| Correct Answers | 3 |
| Incorrect Answers | 2 |
| Hints Used | 1 |

**Expected Outcome:** The agent should find a very short learning path since the student is already close to mastery.

**Actual Outcome:**

| Metric | Result |
|--------|--------|
| Path Length | 3 steps |
| Nodes Expanded | 3 |
| Search Time | 0.0000s |
| Final Knowledge | 88% |
| Status | PASS |

---

## Summary of Results

| Test Case | Path Length | Nodes Expanded | Time | Status |
|-----------|-------------|----------------|------|--------|
| Beginner Student | 12 | 168 | 0.0016s | PASS |
| Intermediate Student | 7 | 75 | 0.0007s | PASS |
| Advanced Student | 3 | 3 | 0.0000s | PASS |

**Overall Status:** All tests passed

The agent successfully adapts to different starting levels and finds efficient paths to mastery in all cases.