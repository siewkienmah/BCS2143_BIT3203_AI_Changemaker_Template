"""
AI Tutor Agent using A* Search
Author: Teng Jing Xuan
Student ID: QIU-202507-008552
"""

import heapq
import time
import random
from typing import List, Tuple, Optional, Set

class State:
    """Represents the current state of the student-tutor interaction."""
    
    def __init__(self, 
                 topic: str,
                 difficulty: int,
                 knowledge_level: float,
                 correct_count: int,
                 incorrect_count: int,
                 hint_count: int,
                 questions_answered: int,
                 history: List[str] = None):
        self.topic = topic
        self.difficulty = difficulty  # 1-10
        self.knowledge_level = knowledge_level  # 0-100
        self.correct_count = correct_count
        self.incorrect_count = incorrect_count
        self.hint_count = hint_count
        self.questions_answered = questions_answered
        self.history = history or []
        self.parent = None
        self.action = None
        self.g = 0  # Cost from start
        self.h = 0  # Heuristic value
        
    def __lt__(self, other):
        """For priority queue ordering."""
        return (self.g + self.h) < (other.g + other.h)
    
    def __eq__(self, other):
        return (self.topic == other.topic and 
                self.difficulty == other.difficulty and
                self.knowledge_level == other.knowledge_level)
    
    def __hash__(self):
        return hash((self.topic, self.difficulty, self.knowledge_level))
    
    def is_goal(self) -> bool:
        """Goal: Mastery achieved (80%+ knowledge) across all topics."""
        return self.knowledge_level >= 80 and self.questions_answered >= 5
    
    def copy(self):
        """Create a copy of the state."""
        new_state = State(
            topic=self.topic,
            difficulty=self.difficulty,
            knowledge_level=self.knowledge_level,
            correct_count=self.correct_count,
            incorrect_count=self.incorrect_count,
            hint_count=self.hint_count,
            questions_answered=self.questions_answered,
            history=self.history.copy()
        )
        new_state.g = self.g
        new_state.h = self.h
        return new_state


class TutorAgent:
    """AI Tutor using A* Search algorithm."""
    
    def __init__(self):
        self.nodes_expanded = 0
        self.search_time = 0
        self.path = []
        self.max_difficulty = 10
        self.min_difficulty = 1
        
    def get_actions(self, state: State) -> List[Tuple[str, State]]:
        """Generate possible actions from current state."""
        actions = []
        
        # Action 1: Increase difficulty (if not at max)
        if state.difficulty < self.max_difficulty:
            new_state = state.copy()
            new_state.difficulty += 1
            new_state.action = "increase_difficulty"
            actions.append(("increase_difficulty", new_state))
        
        # Action 2: Decrease difficulty (if not at min)
        if state.difficulty > self.min_difficulty:
            new_state = state.copy()
            new_state.difficulty -= 1
            new_state.action = "decrease_difficulty"
            actions.append(("decrease_difficulty", new_state))
        
        # Action 3: Provide hint (if less than 3 hints used)
        if state.hint_count < 3:
            new_state = state.copy()
            new_state.hint_count += 1
            new_state.action = "provide_hint"
            actions.append(("provide_hint", new_state))
        
        # Action 4: Display learning content
        new_state = state.copy()
        new_state.action = "display_content"
        actions.append(("display_content", new_state))
        
        return actions
    
    def heuristic(self, state: State) -> float:
        """
        Estimate the 'knowledge gap' to guide search.
        Lower heuristic = closer to goal.
        """
        # Gap to reach 80% mastery
        knowledge_gap = max(0, 80 - state.knowledge_level)
        
        # Bonus for correct answers (reduces gap)
        correct_bonus = state.correct_count * 5
        
        # Penalty for incorrect answers (increases gap)
        incorrect_penalty = state.incorrect_count * 3
        
        # Calculate heuristic
        h = knowledge_gap - correct_bonus + incorrect_penalty
        
        # Add small penalty for using hints (encourages independent learning)
        h += state.hint_count * 2
        
        return max(0, h)  # Never negative
    
    def transition_model(self, state: State, action: str) -> State:
        """Apply action to state and return new state."""
        new_state = state.copy()
        
        if action == "increase_difficulty":
            new_state.difficulty = min(new_state.difficulty + 1, self.max_difficulty)
            # Simulate student response: 70% chance of correct at higher difficulty
            if random.random() < 0.7:
                new_state.correct_count += 1
                new_state.knowledge_level = min(100, new_state.knowledge_level + 10)
            else:
                new_state.incorrect_count += 1
                new_state.knowledge_level = max(0, new_state.knowledge_level - 5)
                
        elif action == "decrease_difficulty":
            new_state.difficulty = max(new_state.difficulty - 1, self.min_difficulty)
            # Simulate student response: 90% chance of correct at lower difficulty
            if random.random() < 0.9:
                new_state.correct_count += 1
                new_state.knowledge_level = min(100, new_state.knowledge_level + 15)
            else:
                new_state.incorrect_count += 1
                new_state.knowledge_level = max(0, new_state.knowledge_level - 3)
                
        elif action == "provide_hint":
            new_state.hint_count += 1
            # Hint improves chance of correct answer
            if random.random() < 0.6:
                new_state.correct_count += 1
                new_state.knowledge_level = min(100, new_state.knowledge_level + 5)
            else:
                new_state.incorrect_count += 1
                
        elif action == "display_content":
            # Learning content always helps a little
            new_state.knowledge_level = min(100, new_state.knowledge_level + 2)
            new_state.questions_answered += 1
            
        new_state.history.append(action)
        new_state.g = state.g + 1  # Each action costs 1 step
        
        return new_state
    
    def a_star_search(self, start_state: State) -> Optional[List[State]]:
        """
        A* Search algorithm to find optimal learning path.
        """
        start_time = time.time()
        self.nodes_expanded = 0
        
        # Priority queue: (f_score, counter, state)
        open_set = []
        counter = 0
        heapq.heappush(open_set, (0, counter, start_state))
        
        # Track visited states to avoid cycles
        closed_set = set()
        
        # Track best g_score for each state
        g_score = {start_state: 0}
        
        # Track parent for path reconstruction
        came_from = {}
        
        while open_set:
            current_f, _, current = heapq.heappop(open_set)
            self.nodes_expanded += 1
            
            # Check if goal reached
            if current.is_goal():
                self.search_time = time.time() - start_time
                # Reconstruct path
                path = []
                while current in came_from:
                    path.append(current)
                    current = came_from[current]
                path.append(start_state)
                path.reverse()
                self.path = path
                return path
            
            # Skip if already explored
            if current in closed_set:
                continue
            closed_set.add(current)
            
            # Get all possible actions
            for action, new_state in self.get_actions(current):
                # Apply transition model
                next_state = self.transition_model(current, action)
                next_state.parent = current
                next_state.action = action
                
                # Calculate g_score
                tentative_g = g_score[current] + 1  # Each step costs 1
                
                if next_state in g_score and tentative_g >= g_score[next_state]:
                    continue
                
                # Update best path to this state
                came_from[next_state] = current
                g_score[next_state] = tentative_g
                next_state.g = tentative_g
                next_state.h = self.heuristic(next_state)
                f_score = tentative_g + next_state.h
                
                counter += 1
                heapq.heappush(open_set, (f_score, counter, next_state))
        
        self.search_time = time.time() - start_time
        return None  # No solution found
    
    def get_statistics(self) -> dict:
        """Return search statistics."""
        return {
            "nodes_expanded": self.nodes_expanded,
            "search_time": self.search_time,
            "path_length": len(self.path) if self.path else 0,
            "final_knowledge": self.path[-1].knowledge_level if self.path else 0,
            "hints_used": self.path[-1].hint_count if self.path else 0,
            "questions_answered": self.path[-1].questions_answered if self.path else 0
        }