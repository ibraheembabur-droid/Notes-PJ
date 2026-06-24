# Smart Notes Organizer

# Step 1: Create a sample notes file
with open("notes.txt", "w") as file:
    file.write("Python is easy to learn.\n")
    file.write("Buy groceries tomorrow.\n")
    file.write("Python supports file handling.\n")
    file.write("Meeting at 3 PM.\n")
    file.write("Practice Python coding daily.\n")

print("Sample notes file created.\n")

# Step 2: Preview file content using read(n)
with open("notes.txt", "r") as file:
    preview = file.read(30)  # Read first 30 characters
    print("Preview using read(30):")
    print(preview)
    print()

# Step 3: Read all lines using readlines()
with open("notes.txt", "r") as file:
    lines = file.readlines()

print("All lines using readlines():")
for line in lines:
    print(line.strip())
print()

# Step 4: Loop through the file line by line
print("Reading file line by line:")
with open("notes.txt", "r") as file:
    for line in file:
        print(line.strip())
print()

# Step 5: Filter lines containing the word 'Python'
python_notes = []

with open("notes.txt", "r") as file:
    for line in file:
        if "Python" in line:
            python_notes.append(line)

# Step 6: Copy filtered lines into a new file
with open("python_notes.txt", "w") as file:
    file.writelines(python_notes)

print("Filtered notes saved to 'python_notes.txt'.\n")

# Display filtered notes
print("Filtered Notes:")
for note in python_notes:
    print(note.strip())