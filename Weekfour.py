# File Handling & Exception Handling Assignment

def file_read_write(filename, new_filename):
    """
    Reads a file, modifies its content, and writes to a new file.
    In this example: we convert all text to uppercase.
    """
    try:
        with open(filename, "r") as infile:   # Open file for reading
            content = infile.readlines()      # Read all lines

        # Modify: Convert each line to uppercase
        modified_content = [line.upper() for line in content]

        # Write modified content to a new file
        with open(new_filename, "w") as outfile:
            outfile.writelines(modified_content)

        print(f"File successfully modified and saved as '{new_filename}'")

    except FileNotFoundError:
        print("Error: The file does not exist!")
    except PermissionError:
        print("Error: You don’t have permission to read this file.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


# Main Program (Error Handling Lab 🧪)
if __name__ == "__main__":
    filename = input("Enter the filename to read: ")
    new_filename = "output.txt"   # You can change this if needed

    file_read_write(filename, new_filename)
