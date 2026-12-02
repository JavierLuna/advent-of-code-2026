from collections import defaultdict, Counter

FILE = "input.txt"

WAYPOINTS = "roygbv"
STARTING_POSITION = "r"
N_WAYPOINTS = len(WAYPOINTS)
DISTANCES = defaultdict(dict)

# Pre-compute distances between waypoints

for i, c in enumerate(WAYPOINTS):
    DISTANCES[c][c] = N_WAYPOINTS
    DISTANCES[c]["path"] = [c]
    for j in range(N_WAYPOINTS):
        j += 1
        DISTANCES[c][WAYPOINTS[(i + j) % N_WAYPOINTS]] = j
        DISTANCES[c]["path"].append(WAYPOINTS[(i + j) % N_WAYPOINTS])
    DISTANCES[c]["path"] = DISTANCES[c]["path"][::-1]

with open(FILE) as f:
    program = f.readline().strip()


def execute_program(program: str) -> int:
    current_position = STARTING_POSITION
    distance_traveled = 0
    for next_position in program:
        distance_traveled += DISTANCES[current_position][next_position]
        current_position = next_position
    return distance_traveled


def rearrange_symbols(program: str) -> str:
    symbols = Counter(program)
    new_program = []
    current_position = STARTING_POSITION
    while sum(symbols.values()) > 0:
        for far_waypoint in DISTANCES[current_position]["path"]:
            if symbols[far_waypoint] > 0:
                symbols[far_waypoint] -= 1
                new_program.append(far_waypoint)
                current_position = far_waypoint
                break

    return "".join(new_program)


print(f"Part 1: {execute_program(program)}")
print(f"Part 2: {execute_program(rearrange_symbols(program))}")
