from generators.prim import prim
from generators.wilson import wilson
from generators.kruskal import kruskal
from generators.recursive_backtracker import recursive_backtracker

# Registry of selectable maze generation algorithms: (display name, function).

GENERATORS = [
    ("Recursive Backtracker", recursive_backtracker),
    ("Prim's", prim),
    ("Kruskal's", kruskal),
    ("Wilson's", wilson)
]
