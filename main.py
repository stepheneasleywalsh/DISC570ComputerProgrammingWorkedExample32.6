f = open("evens.txt", "w")  # Open the file in write mode

for x in range(1, 51):
    if x != 50:
        f.write(str(2 * x) + "\n")  # Write number with newline
    else:
        f.write(str(2 * x))         # Write last number without newline

f.close()  # Close the file