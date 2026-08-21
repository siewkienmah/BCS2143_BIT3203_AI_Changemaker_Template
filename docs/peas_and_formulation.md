# PEAS and Formal AI Problem Formulation

## PEAS

### Performance Measure
Success is quantified via progress in the students' knowledge, which is quantified through the growth of percentage points, the number of attempts to achieve the mastery of material, the usage of tips given by the system, as well as general performance, expressed in nodes expanded and time taken. The measure of the performance also takes account of the ratio between the speed of performing the task and its accuracy.

### Environment
An agent works in a learning environment that is digitally simulated and includes various elements including topics, level of difficulty, questions, hints and content to study. The aforementioned environment possesses features like being partially observable, static, sequential and discrete.

### Actuators
The agent has the ability to vary the level of difficulty, give clues, present learning materials and tick a topic as finished.

### Sensors
The agent is aware of performance of students, actual time spent on tasks, as well as any hints given and acquired knowledge.

---

## State or variables

A state is characterized not only by the current learning topic, but also by the difficulty level measured as an integer from 1 to 10, knowledge level from 0 to 100, number of correct and incorrect answers, number of hints used from 0 to 3, and number of questions answered.

---

## Initial state

The starting state allows the difficulty to be set to 1, knowledge to be set to 0, and all counters to be set to zero.

---

## Actions or domains

Actions available include increasing difficulty, decreasing difficulty, giving a hint, and showing learning content.

---

## Transition model or constraints

Giving a correct answer results in an increase of knowledge by anywhere from 10 to 15 and could permit raising the difficulty. Giving a wrong answer means that 3-5 points may be taken off the knowledge level and might necessitate lowering the difficulty. Giving a hint increases knowledge by 5 if the learner correctly answers the question afterward. Showing the content raises knowledge by 2 points and does not have any penalty.

---

## Goal test

The objective is accomplished when the knowledge level is at least 80 percent and a minimum of 5 questions have been solved.

---

## Path cost

An action is assigned 1 step in cost, whereby a smaller cost entails better learning effectiveness.

---

## Heuristic, where applicable

As for the heuristic function, it is defined as the maximum value between 0 and the difference between 80 and current knowledge level plus 5 times the number of correct answers minus 3 times the number of incorrect answers minus 2 times the number of used hints. Essentially, the heuristic reflects the amount of learning effort remaining, rewarding correct answers, and penalising incorrect answers as well as hints.