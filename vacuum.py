"""
Simple Vacuum Cleaner Agent
============================
This implements a SIMPLE REFLEX AGENT for a two-room vacuum world.

Agent Design Vocabulary:
    - PERCEPT   : What the agent currently senses (its location + room status)
    - ACTION    : What the agent decides to do based on the percept
    - ENVIRONMENT: The state of the world (which rooms are dirty/clean)
    - PERFORMANCE: We track total actions taken — fewer is better

The Environment:
    Two rooms: 'L' (Left) and 'R' (Right)
    Each room can be 'Dirty' or 'Clean'
    The agent occupies exactly one room at a time

The Reflex Rule (the agent's entire "brain"):
    IF current room is Dirty  → SUCK
    ELSE IF location is Left  → MOVE RIGHT
    ELSE IF location is Right → MOVE LEFT
    (keep moving until everything is clean)
"""

import random  # Used to randomly generate starting environments for testing


# ─────────────────────────────────────────────────────────────────
# 1. The Environment
# ─────────────────────────────────────────────────────────────────
# We represent the environment as a simple dictionary.
# Keys are room names, values are their cleanliness status.
# The agent's location is tracked separately.

def create_environment(left_status, right_status):
    """
    Creates and returns the initial environment state.

    Parameters:
        left_status  : 'Dirty' or 'Clean' — initial state of left room
        right_status : 'Dirty' or 'Clean' — initial state of right room

    Returns:
        A dict representing the full environment.
    """
    return {
        'L': left_status,
        'R': right_status
    }


# ─────────────────────────────────────────────────────────────────
# 2. The Sensor — What the Agent Perceives
# ─────────────────────────────────────────────────────────────────
# In a real robot, sensors would be cameras or dust detectors.
# Here, the sensor simply reads the current room's status.

def sense(location, environment):
    """
    Returns the agent's current percept: where it is and what it sees.

    A percept is a snapshot of what the agent can observe RIGHT NOW.
    It does not know the state of rooms it is not currently in —
    this makes it a partially observable environment.

    Parameters:
        location    : current room ('L' or 'R')
        environment : the full environment dict

    Returns:
        A tuple (location, room_status)
    """
    room_status = environment[location]
    return (location, room_status)


# ─────────────────────────────────────────────────────────────────
# 3. The Agent Function — The "Brain"
# ─────────────────────────────────────────────────────────────────
# This is the core of the agent. It maps a percept to an action.
# A simple reflex agent uses CONDITION → ACTION rules (like if/else).
# It has NO memory — it only reacts to what it currently sees.

def agent_function(percept):
    """
    The simple reflex agent's decision function.

    Given a percept, it returns the appropriate action using
    a set of condition-action rules.

    Parameters:
        percept : tuple of (location, room_status)

    Returns:
        action : string — one of 'Suck', 'MoveRight', 'MoveLeft'
    """
    location, room_status = percept

    # Rule 1: If the current room is dirty, clean it immediately.
    # This rule has highest priority — always clean before moving.
    if room_status == 'Dirty':
        return 'Suck'

    # Rule 2: If the room is clean but we're on the left,
    # move right to check the other room.
    elif location == 'L':
        return 'MoveRight'

    # Rule 3: If the room is clean and we're on the right,
    # move left to check the other room.
    elif location == 'R':
        return 'MoveLeft'


# ─────────────────────────────────────────────────────────────────
# 4. The Actuator — Executing Actions
# ─────────────────────────────────────────────────────────────────
# Actuators are the agent's way of affecting its environment.
# After the brain decides, the actuator carries out the decision.

def execute_action(action, location, environment):
    """
    Applies the agent's chosen action to the environment.
    Returns the new location after the action.

    Parameters:
        action      : the decided action string
        location    : current room
        environment : the current environment dict (modified in-place)

    Returns:
        new_location : the agent's location after the action
    """
    if action == 'Suck':
        # Clean the current room — update the environment
        environment[location] = 'Clean'
        return location  # Agent stays in same room after sucking

    elif action == 'MoveRight':
        return 'R'  # Agent moves to right room

    elif action == 'MoveLeft':
        return 'L'  # Agent moves to left room


# ─────────────────────────────────────────────────────────────────
# 5. Check if the Goal is Reached
# ─────────────────────────────────────────────────────────────────

def all_clean(environment):
    """Returns True if every room in the environment is Clean."""
    return all(status == 'Clean' for status in environment.values())


# ─────────────────────────────────────────────────────────────────
# 6. The Simulation Loop — Running the Agent
# ─────────────────────────────────────────────────────────────────

def run_vacuum_agent(start_location, left_status, right_status, max_steps=10):
    """
    Runs the vacuum cleaner agent from a given starting state.

    Parameters:
        start_location : 'L' or 'R' — where the agent starts
        left_status    : initial cleanliness of left room
        right_status   : initial cleanliness of right room
        max_steps      : safety limit to prevent infinite loops

    Returns:
        steps_taken : number of actions performed
    """
    # Set up the world
    environment = create_environment(left_status, right_status)
    location = start_location
    steps = 0

    print(f"\n{'='*52}")
    print(f"  VACUUM AGENT SIMULATION")
    print(f"  Starting location : Room {location}")
    print(f"  Left room         : {environment['L']}")
    print(f"  Right room        : {environment['R']}")
    print(f"{'='*52}")

    # Keep acting until all rooms are clean or we hit the step limit
    while not all_clean(environment) and steps < max_steps:
        steps += 1

        # Step A: Sense — the agent observes its current situation
        percept = sense(location, environment)

        # Step B: Think — the agent decides what to do
        action = agent_function(percept)

        # Step C: Act — the agent carries out its decision
        new_location = execute_action(action, location, environment)

        # Log this step so we can trace the agent's reasoning
        print(f"\n  Step {steps}:")
        print(f"    Percept  → Location: {percept[0]}, Room status: {percept[1]}")
        print(f"    Decision → {action}")
        print(f"    State    → L: {environment['L']} | R: {environment['R']}")

        location = new_location  # Move agent to new position

    # Report outcome
    print(f"\n{'─'*52}")
    if all_clean(environment):
        print(f"  All rooms clean! Completed in {steps} step(s).")
    else:
        print(f"  Max steps reached. Some rooms may still be dirty.")
    print(f"{'='*52}\n")

    return steps


# ─────────────────────────────────────────────────────────────────
# 7. Test All Four Possible Starting Scenarios
# ─────────────────────────────────────────────────────────────────
# There are exactly 4 possible initial states of the environment
# (Left Dirty/Clean × Right Dirty/Clean). The agent should handle
# all of them correctly from any starting location.

if __name__ == "__main__":

    print("\n" + "="*52)
    print("  TESTING ALL INITIAL ENVIRONMENT CONFIGURATIONS")
    print("="*52)

    scenarios = [
        # (start_location, left_room, right_room, label)
        ('L', 'Dirty', 'Dirty',  "Both rooms dirty, start Left"),
        ('R', 'Dirty', 'Dirty',  "Both rooms dirty, start Right"),
        ('L', 'Dirty', 'Clean',  "Left dirty, Right clean, start Left"),
        ('R', 'Clean', 'Dirty',  "Left clean, Right dirty, start Right"),
        ('L', 'Clean', 'Clean',  "Both rooms already clean — nothing to do"),
    ]

    for i, (start, left, right, label) in enumerate(scenarios, 1):
        print(f"\n  ── Scenario {i}: {label}")
        run_vacuum_agent(start, left, right)