# create and write to a file
file = open('Coolfile.pdf', 'w')
file.write("Boom booom , mind blowing stuff my G Absolutely mental bruv")
file.close()

# read from the file
file = open('Coolfile.pdf', 'r')
data = file.read()
file.close()

# modify the content (for example: make it uppercase)
modified_data = data.upper()

# write the modified version to a new file
file = open('ModifiedCoolfile.pdf', 'w')
file.write(modified_data)
file.close()

print("Original content:", data)
print("Modified content:", modified_data)
