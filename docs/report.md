# AI Tutor for Personalised Learning in Underserved Schools

## Competition Description 

AI Tutor for Personalised Learning is an intelligent agent that adapts to each student’s unique learning pace and knowledge gaps. Using A* search with a custom heuristic, the system finds the optimal learning path to help students reach 80% mastery in any topic. The agent adjusts difficulty, provides hints, and recommends review content based on real-time performance. Designed for underserved communities, this low-cost, scalable solution aims to bridge the global education gap by delivering quality, one-to-one tutoring to students without access to individual instruction. The prototype demonstrates that AI can make personalised education accessible, equitable, and effective, directly supporting SDG 4: Quality Education.

---

## 1. Problem Statement

There are 250 million children who are not attending any form of educational institution while many more children attend schools with overcrowded classrooms meaning they do not get individual attention when it comes to learning (UNESCO, 2023). Moreover, the World Bank also reports that learning poverty impacts more than 70% of children within low-income counties and learning poverty is defined as people's inability to read and comprehend a simple text by 10 years old (World Bank, 2022). In Sub-Saharan Africa, for example, the reality is worrying since the number of those who can read a simple sentence at the age of 10 does not exceed 50%.

In underprivileged neighborhoods, there are normally more pupils than teachers in ratios as staggering as 40 to 1 which restricts any possibilities of personalized education. Pupils who lag behind seldom manage to recover lost time and their more skilled peers are forced to follow the same boring curriculum. The COVID-19 pandemic worsened the situation, as its consequences brought about school closures and unsatisfactory distance learning that will leave millions of children behind forever. This is not just a failure of education but rather a failure of humanitarianism which leads to situations with lower income, poverty, and inequality passed from one generation to another.

This challenge can be solved with an AI-based educational system that works as a private tutor that can adapt to the particular student's knowledge, give hints to formulate answers, and regulate the level of difficulty. The system will also act as a tutor that won’t substitute humans at work but rather give useful information and relieve them from dealing with grading.


## 2. Target Users

The main users are students from elementary and secondary schools from disadvantaged communities, especially where education is poor-quality, where large classes are held, or where students cannot afford tutoring. Teachers represent secondary users, as they can use the information about students’ learnings, while headmasters may collect data on educational performance of the whole educational establishment.

Different accessibility aspects are taken into consideration in the design of the system. The design of the system is designed to be used in areas with low connectivity; therefore, it is designed in such a way that it works offline. The interface of the system is very user-friendly in the sense that even illiterate users can operate it. The system is also compatible with screen reader software to help visually impaired users and has voice-based instructions that may assist students having difficulties in reading.


## 3. Social Value and SDG Alignment

The project directly contributes to Sustainable Development Goal (SDG) 4: Quality Education, especially its targets: Target 4.1 requires every boy and girl to achieve free, inclusive, high-quality education, and Target 4.5 focuses on elimination of gender and other discrimination in education.

The social benefits of this initiative are many-layered. Customisation in education lessens the achievement disparities between privileged and disadvantaged learners. Adaptive learning increases efficiency by cutting the time spent on materials that students have mastered or have not yet grasped. As students succeed in mastering the knowledge at their pace, they become more autonomous. The automated feedback reduces the teachers’ burden and allows them to help students effectively.


## 4. PEAS Description

**Performance Measure**
Success is quantified via progress in the students' knowledge, which is quantified through the growth of percentage points, the number of attempts to achieve the mastery of material, the usage of tips given by the system, as well as general performance, expressed in nodes expanded and time taken. The measure of the performance also takes account of the ratio between the speed of performing the task and its accuracy.

**Environment**
An agent works in a learning environment that is digitally simulated and includes various elements including topics, level of difficulty, questions, hints and content to study. The aforementioned environment possesses features like being partially observable, static, sequential and discrete.

**Actuators**
The agent has the ability to vary the level of difficulty, give clues, present learning materials and tick a topic as finished.

**Sensors**
The agent is aware of performance of students, actual time spent on tasks, as well as any hints given and acquired knowledge.


## 5. Formal AI Problem Formulation

**State**
A state is characterized not only by the current learning topic, but also by the difficulty level measured as an integer from 1 to 10, knowledge level from 0 to 100, number of correct and incorrect answers, number of hints used from 0 to 3, and number of questions answered.

**Initial State**
The starting state allows the difficulty to be set to 1, knowledge to be set to 0, and all counters to be set to zero.
ty = 1, knowledge = 0, all counters zero.

**Actions**
Actions available include increasing difficulty, decreasing difficulty, giving a hint, and showing learning content.

**Transition Model**
Giving a correct answer results in an increase of knowledge by anywhere from 10 to 15 and could permit raising the difficulty. Giving a wrong answer means that 3-5 points may be taken off the knowledge level and might necessitate lowering the difficulty. Giving a hint increases knowledge by 5 if the learner correctly answers the question afterward. Showing the content raises knowledge by 2 points and does not have any penalty.

**Goal Test**
The objective is accomplished when the knowledge level is at least 80 percent and a minimum of 5 questions have been solved.

**Path Cost**
An action is assigned 1 step in cost, whereby a smaller cost entails better learning effectiveness.

**Heuristic (Knowledge Gap)**
As for the heuristic function, it is defined as the maximum value between 0 and the difference between 80 and current knowledge level plus 5 times the number of correct answers minus 3 times the number of incorrect answers minus 2 times the number of used hints. Essentially, the heuristic reflects the amount of learning effort remaining, rewarding correct answers, and penalising incorrect answers as well as hints.


## 6. AI Method Justification

There were different reasons behind the selection of A* search. First, it provides an assurance of optimality while utilizing an admissible heuristic. Second, this technique takes care of decision making effectively. Third, the heuristic used is both consistent and inexpensive. Lastly, it achieves a proper balance between exploration and exploitation.

Different methods were explored and rejected in the end. For example, breadth-first search and depth-first search are rather inefficient methods when dealing with large state spaces because they do not provide any heuristic assistance. Greedy search may also cause problems and get stuck in local conditions. Finally, constraint satisfaction problems are not well-suited for dynamically changing environments.


## 7. Prototype Architecture

The prototype of the model includes three components. First, the State class is responsible for the immutable representation of the interaction between students and tutors. Secondly, the TutorAgent class is accountable for implementing A* search algorithm, heuristic function, and transition model. Thirdly, the script called main.py performs the execution of the tutor and completion of three test cases.


## 8. Testing and Results

For the purpose of evaluating the operation of the system three tests have been conducted. In the first test, a novice student was employed with initial parameters being difficulty level 1 and knowledge level 0. The novice student managed to acquire 12 steps and a total of 168 nodes visited. In the second test, an intermediate student was employed with initial parameters being difficulty level 5 and knowledge level 40. The students’ progress was limited to 7 steps and 75 visited nodes in this case. Finally, an advanced student was selected for the third test with initial parameters of the student being difficulty level 8 and knowledge level 60. In this case, only 3 steps and 3 nodes were visited. All the test cases proved to be successful.


**Table 1: Test Case Results**

| Test Case | Path Length | Nodes Expanded | Time | Status |
|-----------|-------------|----------------|------|--------|
| Beginner Student | 12 | 168 | 0.0016s | PASS |
| Intermediate Student | 7 | 75 | 0.0007s | PASS |
| Advanced Student | 3 | 3 | 0.0000s | PASS |

## 9. Limitations

The existing prototype suffers from many limitations. The response of the system is based on virtual students. We have only tested a single topic area by using the prototype. Moreover, no actual curriculum content has been used. The current system does not store any user information. Ultimately, the prototype lacks many accessibility features.


## 10. Responsible AI Reflection

**Fairness and Bias**: 
The design of the system must be designed to eliminate biases of any kind, including cultural, socio-economic, gender-based, etc. For instance, if the system draws upon cultural references with which learners belonging to a certain cultural group are not familiar, they may be unfairly penalized by the system. To remedy this situation, we advise everyone to audit the question bank for inclusive content.

**Privacy**:
In the current design, there is no retention of personal information. In future implementations, it would be essential to employ anonymized identification methods in accordance with data protection legislation.

**Safety**: 
The students may become annoyed by false clues or unexpected difficulty levels. We recommend that a human being be involved in order to guarantee suitable assistance from the system.

**Transparency**: 
The system logs its decisions such as changes of difficulty levels and provides explanations to its users.

**Accessibility**: 
The design is intended to be suitable for low-bandwidth conditions. The subsequent versions must provide the opportunity to use screen readers and voice input systems.

**Environmental Sustainability**: 
The Python code is lightweight, therefore, it operates without demanding heavy computing power.

**Risk Mitigation**: 
Pilot tests, along with training teachers and ensuring the presence of feedback loops will allow minimizing the risks.


## 11. Deployment, Scalability, and Cost

The deployment procedure starts with testing the system at three to five underrepresented schools wherein the AI Tutor will be utilized in the current computer-aided learning programs. While carrying out this pilot exercise, data regarding the application of the system and reactions from both teachers and learners will be gathered in evaluating problems related to accessibility and content shortages related to the software. These responses would be key in adapting the system before it is established. With regard to the system design, it can easily do away with the use of equipment suited to specific levels of education and the respective languages. In case of low-connectivity sites, a cloud- based system will be required to ensure that students manage to learn whenever they are unable access the internet. The total financial costs, on the ability to maintain affordability of the content and the system as whole will depend on the community’s common use of existing technology.


## 12. Conclusion

This project illustrates how A* search can effectively tailor educational paths to students from disadvantaged backgrounds. The A* algorithm takes into account various levels of experience while optimizing learning paths, allowing students to gain knowledge efficiently. Although the current prototype relies on data from simulated students, it can be used in real-life situations in compliance with SDG 4. Nonetheless, this project does not intend to substitute human instructors, but to provide them with a unique set of tools to enhance their work.


---

## References

UNESCO. (2023). Global Education Monitoring Report 2023. UNESCO Publishing.

World Bank. (2022). Learning Poverty: Progress and Challenges. World Bank Group.

Russell, S., & Norvig, P. (2021). Artificial Intelligence: A Modern Approach* (4th ed.). Pearson.

Holmes, W., Bialik, M., & Fadel, C. (2019). Artificial Intelligence in Education. Center for Curriculum Redesign.