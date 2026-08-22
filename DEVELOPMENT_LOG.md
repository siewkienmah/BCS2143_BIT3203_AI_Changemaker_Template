# Development Log

Record substantive decisions, implementation progress, testing and debugging. Do not list trivial file saves.

## 24 July 2026 — Concept checkpoint

- Problem and target users:
  - Defined the problem: Over 250 million children out of school, lack of personalised learning in underserved communities.
  - Target users: Primary and secondary school students in underserved communities, and their teachers.
- Evidence and social value:
  - Evidence: UNESCO and World Bank reports on learning poverty (70%+ in low-income countries).
  - Social value: Supports SDG 4: Quality Education, bridges education gap, empowers teachers with actionable data.
- Draft PEAS:
  - Performance: Improvement in test scores and concept mastery.
  - Environment: Digital learning platform (tablet/web app).
  - Actuators: Display content, provide hints, adjust difficulty.
  - Sensors: Student answers, time spent, hint requests, confidence levels.
- Proposed AI method:
  - A* Search with a custom heuristic (knowledge gap estimation).
- Risks or questions:
  - Need to confirm that A* Search is appropriate for a sequential decision-making problem.
  - Need to design a realistic transition model and heuristic.

## 30 July 2026 — Technical checkpoint

- Formal problem formulation:
  - State: topic, difficulty (1-10), knowledge (0-100), correct/incorrect counts, hints used (0-3), questions answered.
  - Actions: increase_difficulty, decrease_difficulty, provide_hint, display_content.
  - Transition model: Correct answer → +10-15 knowledge, incorrect → -3-5 knowledge, hint → +5 if correct, content → +2.
  - Goal: knowledge >= 80% and at least 5 questions answered.
  - Heuristic: h = max(0, 80 - knowledge) - (correct * 5) + (incorrect * 3) + (hint * 2).
- Working baseline:
  - Implemented State and TutorAgent classes in `agent.py`.
  - Implemented A* search algorithm with heuristic and transition model.
  - Created `main.py` to run the tutor and execute test cases.
- Algorithm or heuristic decisions:
  - A* Search selected for optimality, consistency, and computational efficiency.
  - Heuristic designed to reward correct answers and penalise incorrect answers and hints.
- Testing completed:
  - Ran initial tests with beginner, intermediate, and advanced student profiles.
  - All tests passed with path lengths of 13, 7, and 3 steps.
- Problems found and corrections:
  - Initially, the heuristic was not rewarding correct answers enough. Adjusted the formula to include correct_bonus (correct * 5).

## 4 August 2026 — Readiness checkpoint

- Three test cases and results:
  - Test 1 (Beginner Student): difficulty 1, knowledge 0 → path length 13, nodes 197, PASS.
  - Test 2 (Intermediate Student): difficulty 5, knowledge 40 → path length 7, nodes 87, PASS.
  - Test 3 (Advanced Student): difficulty 8, knowledge 60 → path length 3, nodes 4, PASS.
- Responsible AI reflection:
  - Fairness and Bias: Ensure question banks are culturally inclusive.
  - Privacy: No personal data stored; future versions to use anonymised identifiers.
  - Safety: Human-in-the-loop oversight for hints and difficulty adjustments.
  - Transparency: All decisions logged and explainable.
  - Accessibility: Low-bandwidth, offline-capable design; future support for screen readers and voice input.
- Limitations:
  - Simulated student responses (not real users).
  - Only one topic domain tested.
  - No integration with actual curriculum or content.
  - No persistent user data storage.
  - Limited accessibility features.
- Slides and video status:
  - Video script drafted.
  - Slides and video not yet finalised.
- Remaining work:
  - Record video.
  - Create presentation slides.
  - Finalise report and export as PDF.
  - Complete AI-Use Declaration and Development Log.

## 11 August 2026 — Video script added

- Completed and added video script to `presentation/video_script.md`.

## 16 August 2026 — Video recorded and uploaded

- Recorded 2-minute competition video.
- Uploaded to YouTube.
- Updated `VIDEO_LINK.md` with the link and details.
- Duration: 1 minute 34 seconds.
- Student's own voice used: Yes.

## 17 August 2026 — Final submission preparation

- Created 5 presentation slides using content from `slides_content.md`.
- Saved as `QIU-202507-008552_TengJingXuan_Slides.pdf` in `presentation/` folder.
- Finalised report with all required sections.
- Report saved as `Teng Jing Xuan_QIU-202507-008552_BIT3203_Written Report.pdf`.
- Completed AI-Use Declaration and Development Log.
- All 3 test cases passing with correct results (Intermediate: 87 nodes).
- Final commit SHA: 52daf7949a1d76c6c2fb9d395bfd5e8af92f056d
- Final tag: v1.0-final
- All deliverables complete: report, code, slides, video, AI declaration, development log.
- Repository fully updated and pushed.

## 21 August 2026 — Final review and updates

- Re-ran tests and updated all documentation with latest results:
  - Beginner Student: path length 12, nodes 168, time 0.0016s
  - Intermediate Student: path length 7, nodes 75, time 0.0007s
  - Advanced Student: path length 3, nodes 3, time 0.0000s
- Updated `docs/report.md` Section 8 with new test results.
- Updated `README.md` (root) with latest test results table.
- Updated `src/README.md` with latest test results.
- Updated `tests/README.md` with latest test results.
- Updated `results/README.md` with latest test output and metrics.
- Updated `presentation/slides_content.md` and re-exported slides PDF with new numbers.
- Updated `DEVELOPMENT_LOG.md` with all changes.
- Verified all files are consistent and ready for submission.
- Final deadline confirmed: **24 August 2026**.

## 24 August 2026 — Final submission

- Final commit SHA: 52daf7949a1d76c6c2fb9d395bfd5e8af92f056d
- Final tag: v1.0-final
- All deliverables complete: report, code, slides, video, AI declaration, development log.
- Repository fully updated and pushed.
- Ready for submission to Turnitin and eQIU.