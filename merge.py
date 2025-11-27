# scores.py (LOCAL BRANCH)
import sys

if len(sys.argv) < 2:
    print("Usage: python scores.py <scores separated by space>")
    sys.exit()

# Example: python scores.py 50 60 70
scores = list(map(float, sys.argv[1:]))

total = sum(scores)
average = total / len(scores)
maximum = max(scores)
minimum = min(scores)

print("Sum of scores:", total)
print("Average of scores:", average)
print("Maximum score:", maximum)
print("Minimum score:", minimum)
