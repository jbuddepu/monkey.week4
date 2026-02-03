from collections import deque

# State: (monkey_pos, box_pos, monkey_on_box, has_banana)

def solve(monkey_pos, box_pos, banana_pos):
    initial_state = (monkey_pos, box_pos, False, False)
    goal_state = lambda s: s[3]  # has_banana == True

    queue = deque()
    queue.append((initial_state, []))
    visited = set()

    while queue:
        (state, path) = queue.popleft()

        if state in visited:
            continue
        visited.add(state)

        monkey, box, on_box, has_banana = state

        if goal_state(state):
            return path

        # 1. Monkey moves
        for pos in ["A", "B", "C"]:
            if pos != monkey and not on_box:
                queue.append(((pos, box, False, False),
                              path + [f"Monkey moves to {pos}"]))

        # 2. Monkey pushes box
        if monkey == box and not on_box:
            for pos in ["A", "B", "C"]:
                if pos != box:
                    queue.append(((pos, pos, False, False),
                                  path + [f"Monkey pushes box to {pos}"]))

        # 3. Monkey climbs box
        if monkey == box and not on_box:
            queue.append(((monkey, box, True, False),
                          path + ["Monkey climbs on box"]))

        # 4. Monkey grabs banana
        if on_box and box == banana_pos:
            queue.append(((monkey, box, True, True),
                          path + ["Monkey grabs banana"]))

    return None


# -------- User Input --------
print("Positions available: A, B, C")

monkey_pos = input("Enter monkey position: ").upper()
box_pos = input("Enter box position: ").upper()
banana_pos = input("Enter banana position: ").upper()

solution = solve(monkey_pos, box_pos, banana_pos)

if solution:
    print("\nSolution Steps:")
    for step in solution:
        print("-", step)
else:
    print("\nNo solution found.")