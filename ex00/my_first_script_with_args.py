import sys

# Exclude the script name (sys.argv[0]) and print the rest
if len(sys.argv) > 1:
    for arg in sys.argv[1:]:
        print(arg)
else:
    print("No arguments provided.")
    