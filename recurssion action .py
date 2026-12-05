
import sys


def countdown(num, depth, show):
    """Recursively count down to 0, returning (total_calls, max_depth)."""
    if show:
        print("  " * (depth - 1) + f"call countdown({num}) at depth {depth}")

    
    if num <= 0:
        return 1, depth

    
    calls, deepest = countdown(num - 1, depth + 1, show)
    return calls + 1, deepest


def countdown_loop(num):
    """Iterative countdown using a loop (uses O(1) stack space)."""
    steps = 0
    while num >= 0:
        steps = steps+ 1
        num = num - 1
    return steps



start = int(input("Count down from which number? "))
print("Trace of countdown(" + str(start) + "):")
calls, deepest = countdown(start, 1, True)
print(f"Total calls: {calls}, Max stack depth: {deepest}\n")



print("Comparing recursion and loop as n grows:")
print(f"{'n':>6} | {'Recursive Calls':>15} | {'Deepest Stack':>13} | {'Loop Steps':>10}")
print("-" * 53)

for n in [10, 100, 500]:
    calls, deepest = countdown(n, 1, False)
    print(f"{n:>6} | {calls:>15} | {deepest:>13} | {countdown_loop(n):>10}")



print(f"\nPython's recursion limit is {sys.getrecursionlimit()} waiting calls.")
print("Trying countdown(5000)...")
try:
    calls, deepest = countdown(5000, 1, False)
except RecursionError:
    print("RecursionError: maximum recursion depth exceeded! The call stack ran out of space.")
