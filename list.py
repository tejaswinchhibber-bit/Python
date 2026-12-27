classmates = ["aiden","paula","ricky","sonia","dan"]
print("class list:", classmates)

print("Total Students:", len(classmates))
print("First:", classmates[0], "| Last:", classmates[-1])
print("First three:", classmates[:3])


def remove_student(names, name):
    """Remove name only if it is in the list. O(n): 'in' and remove() each walk the list."""
    if name in names:
        names.remove(name)
        return True
    return False


classmates.append("Maria")
leaver = input("Which Student leaves the class ?")
print("Remove", leaver + ":", remove_student(classmates, leaver))
print("Remove Kevin (not in class):", remove_student(classmates, "Kevin"))
classmates.sort()
print("Sorted:", classmates)