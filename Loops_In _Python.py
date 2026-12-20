# Python program to print a star pattern based on the number of rows specified by the user
# Get the number of rows from user
n = int(input("Enter the number of rows: "))
# Outer loop for each row
for i in range(1, n+1):
    # Inner loop for each column in the row
    for j in range(i):
        # Print star, end with space instead of new line
        print('*', end=' ')
    # After each row, print a new line
    print()
    
# total_sum= 0
# num = 1
# while num <= 10:
#             total_sum += num
#             num += 1
            
            
# print(f"The Sum Of The First Ten Natural Numbers Is{total_sum}")