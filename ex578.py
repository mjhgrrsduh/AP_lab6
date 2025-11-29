line1 = input()
line2 = input()
set1 = set(line1.split())
set2 = set(line2.split())
common = set1 & set2
print(" ".join(sorted(common)))