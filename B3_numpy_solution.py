import numpy as np

scores = np.array([
    [56, 78, 90],
    [45, 88, 67],
    [90, 92, 85],
    [33, 40, 58],
])

averages = scores.mean(axis=1)
qualifying_rows = np.where(averages >= 70)[0]
scores[:, 0] = np.minimum(scores[:, 0] + 5, 100)
highest_by_subject = scores.max(axis=0)

print("Student averages:", averages)
print("Row indices with average >= 70:", qualifying_rows)
print("Updated scores:\n", scores)
print("Highest mark per subject:", highest_by_subject)

'''
Output:

Student averages: [74.66666667 66.66666667 89.         43.66666667]
Row indices with average >= 70: [0 2]
Updated scores:
 [[61 78 90]
 [50 88 67]
 [95 92 85]
 [38 40 58]]
Highest mark per subject: [95 92 90]

'''