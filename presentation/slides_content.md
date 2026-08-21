# Presentation Slides Content

---

## Slide 1: Title & Problem

**AI Tutor for Personalised Learning**

**The Problem:**
- 250+ million children out of school
- 70% learning poverty in low-income countries
- Overcrowded classrooms: 40+ students per teacher
- One-size-fits-all curriculum leaves many behind

**SDG 4: Quality Education**

---

## Slide 2: Target Users & Solution

**Target Users:**
- Primary/secondary students in underserved communities
- Teachers needing actionable insights
- School administrators tracking progress

**Our AI Solution:**
- Personalised learning path using A* Search
- Adapts difficulty in real-time
- Provides hints and content recommendations
- Achieves 80% mastery efficiently

---

## Slide 3: AI Method (PEAS + Formulation)

| PEAS Element | Description |
|--------------|-------------|
| **Performance** | Knowledge gain, steps to mastery, hints used, nodes expanded |
| **Environment** | Digital learning platform (topics, difficulty levels, content) |
| **Actuators** | Increase/decrease difficulty, provide hint, display content |
| **Sensors** | Correct/incorrect answers, hint requests, time spent |

**State:** topic, difficulty (1-10), knowledge (0-100), correct/incorrect counts, hints used

**Goal:** Knowledge >= 80% + 5 questions answered

**Heuristic:** h = max(0, 80 - knowledge) - (correct * 5) + (incorrect * 3) + (hint * 2)

---

## Slide 4: Results (3 Test Cases)

| Test Case | Path Length | Nodes Expanded | Time | Status |
|-----------|-------------|----------------|------|--------|
| Beginner Student | 12 | 168 | 0.0016s | PASS |
| Intermediate Student | 7 | 75 | 0.0007s | PASS |
| Advanced Student | 3 | 3 | 0.0000s | PASS |

**Key Metrics:**
- Average path length: 7.3 steps
- Total search time: < 0.01s
- All tests passed

---

## Slide 5: Impact & Responsible AI

**Social Impact:**
- Equitable access to quality education
- Empowers students and teachers
- Supports SDG 4: Quality Education

**Responsible AI:**
- Fairness: Content audited for bias
- Privacy: No personal data stored
- Transparency: All decisions logged
- Accessibility: Low-bandwidth, offline-capable

**Future Work:**
- Real student data (with privacy safeguards)
- More subjects and grade levels
- Voice and screen reader support