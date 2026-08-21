"""
AI Tutor for Personalised Learning - Main Program
Author: Teng Jing Xuan
Student ID: QIU-202507-008552
"""

from agent import State, TutorAgent
import time

def run_tutor(student_name: str, topic: str, initial_difficulty: int = 1):
    """
    Run the AI Tutor for a specific student and topic.
    """
    print(f"\n{'='*60}")
    print(f"AI TUTOR FOR PERSONALISED LEARNING")
    print(f"{'='*60}")
    print(f"Student: {student_name}")
    print(f"Topic: {topic}")
    print(f"Initial Difficulty: {initial_difficulty}/10")
    print(f"{'='*60}\n")
    
    # Initialize the agent
    agent = TutorAgent()
    
    # Create initial state
    start_state = State(
        topic=topic,
        difficulty=initial_difficulty,
        knowledge_level=0,
        correct_count=0,
        incorrect_count=0,
        hint_count=0,
        questions_answered=0
    )
    
    print("Searching for optimal learning path...")
    print(f"Initial heuristic: {agent.heuristic(start_state)}")
    print()
    
    # Run A* Search
    solution_path = agent.a_star_search(start_state)
    
    if solution_path:
        print("Optimal learning path found!\n")
        print(f"Path length: {len(solution_path)} steps")
        
        # Display the learning path
        print("\nLearning Path:")
        print("-" * 40)
        
        step_num = 0
        for state in solution_path:
            if step_num == 0:
                print(f"START: Topic='{state.topic}', Difficulty={state.difficulty}")
            else:
                print(f"Step {step_num}: {state.action}")
                print(f"   -> Difficulty: {state.difficulty}")
                print(f"   -> Knowledge: {state.knowledge_level}%")
                print(f"   -> Correct: {state.correct_count}, Incorrect: {state.incorrect_count}")
                print(f"   -> Hints used: {state.hint_count}")
            step_num += 1
        
        # Show statistics
        stats = agent.get_statistics()
        print("\nStatistics:")
        print("-" * 40)
        print(f"Nodes expanded: {stats['nodes_expanded']}")
        print(f"Search time: {stats['search_time']:.4f} seconds")
        print(f"Final knowledge level: {stats['final_knowledge']}%")
        print(f"Questions answered: {stats['questions_answered']}")
        print(f"Hints used: {stats['hints_used']}")
        
    else:
        print("No solution found! Please check the problem formulation.")
    
    return solution_path

def run_tests():
    """
    Run test cases for the AI Tutor.
    """
    print("\n" + "="*60)
    print("RUNNING TEST CASES")
    print("="*60)
    
    test_results = []
    
    # Test Case 1: Beginner student
    print("\nTest 1: Beginner Student, Easy Topic")
    print("-" * 40)
    start = time.time()
    agent = TutorAgent()
    state = State(topic="Basic Math", difficulty=1, knowledge_level=0, correct_count=0, incorrect_count=0, hint_count=0, questions_answered=0)
    solution = agent.a_star_search(state)
    test_results.append({
        "name": "Beginner Student",
        "success": solution is not None,
        "path_length": len(solution) if solution else 0,
        "time": time.time() - start,
        "nodes": agent.nodes_expanded
    })
    
    # Test Case 2: Intermediate student
    print("\nTest 2: Intermediate Student, Medium Topic")
    print("-" * 40)
    start = time.time()
    agent = TutorAgent()
    state = State(topic="Algebra", difficulty=5, knowledge_level=40, correct_count=2, incorrect_count=0, hint_count=0, questions_answered=2)
    solution = agent.a_star_search(state)
    test_results.append({
        "name": "Intermediate Student",
        "success": solution is not None,
        "path_length": len(solution) if solution else 0,
        "time": time.time() - start,
        "nodes": agent.nodes_expanded
    })
    
    # Test Case 3: Advanced student needing review
    print("\nTest 3: Advanced Student, Review Topic")
    print("-" * 40)
    start = time.time()
    agent = TutorAgent()
    state = State(topic="Calculus", difficulty=8, knowledge_level=60, correct_count=3, incorrect_count=2, hint_count=1, questions_answered=5)
    solution = agent.a_star_search(state)
    test_results.append({
        "name": "Advanced Student",
        "success": solution is not None,
        "path_length": len(solution) if solution else 0,
        "time": time.time() - start,
        "nodes": agent.nodes_expanded
    })
    
    # Summary
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    for result in test_results:
        status = "PASS" if result["success"] else "FAIL"
        print(f"{result['name']}: {status}")
        print(f"   Path length: {result['path_length']}")
        print(f"   Nodes expanded: {result['nodes']}")
        print(f"   Time: {result['time']:.4f}s")
    
    return test_results

if __name__ == "__main__":
    # Run the tutor for a sample student
    run_tutor("Student", "Basic Math", 1)
    
    # Run test cases
    run_tests()