# File Hashing Tool

**Module 3 - Programming Assignment**

**Mohawk College**

## Project Overview

For this assignment, I chose to develop a file hashing tool using Python. The program allows users to generate, save, and compare file hashes to check whether a file has been modified. This project relates to network security because hashing is commonly used to verify file integrity. SHA-256 is used by default, but users can also select other supported algorithms.

## Requirements

- Python 3 (I used Python 3.11.5)
- file_hashing.py
- A file to test
- Command Prompt or PowerShell

All the modules used in this program are included with Python, so there is no need to install additional packages.

## Imported Modules

- **hashlib:** Used to generate file hashes and retrieve the available hashing algorithms.
- **argparse:** Used to handle command-line arguments and display the help menu.
- **os:** Used to check if files exist and retrieve their full file paths.

## Program Functions

- **GenerateHash():** Reads the contents of a file and generates its hash using the selected algorithm.
- **SaveHash():** Saves the file path, algorithm, and hash value to a text file.
- **CompareHash():** Compares the current hash with the most recently saved hash for the same file and algorithm.
- **ListAlgorithms():** Displays the available hashing algorithms.

## File Input and Output

The program reads files in binary mode to generate their hashes. It also allows users to save hash values in a separate text file and retrieve them later for comparison. New hashes are added without removing previously saved records.

## How to Use the Program

Open Command Prompt or PowerShell and navigate to the folder where the Python script is saved. Make sure the file being tested is available before running the program.

## Command-Line Arguments

- **file:** Specifies the file being tested.
- **-algorithm:** Selects the hashing algorithm.
- **-save:** Saves the generated hash to a text file.
- **-compare:** Compares the current hash with a saved hash.
- **-quiet:** Hides the normal hash output when saving or comparing.
- **-list:** Displays the available hashing algorithms.
- **-h:** Displays the help menu.

## Command Examples

**Generate a SHA-256 hash:**

py file_hashing.py test.txt

**Generate a SHA-512 hash:**

py file_hashing.py test.txt -algorithm sha512

**Save a hash to a text file:**

py file_hashing.py test.txt -save hashes.txt

**Compare the current hash with a saved hash:**

py file_hashing.py test.txt -compare hashes.txt

**Save a hash without displaying it:**

py file_hashing.py test.txt -quiet -save hashes.txt

**Display the available hashing algorithms:**

py file_hashing.py -list

**Display the help menu:**

py file_hashing.py -h

When comparing hashes, the file path and algorithm must match the information in the saved record.

## Testing

I tested the program using a sample text file called test.txt. I generated its original hash and saved it to hashes.txt. I then ran the comparison command without changing the file, and the program confirmed that both hashes matched.

After that, I changed the contents of test.txt and ran the comparison again. This time, the program reported that the hashes did not match, which confirmed that the changes were detected.

I also tested SHA-512, quiet mode, and incorrect file names to make sure the other features and error messages worked properly.

## Error Handling

Error handling was added to provide clear messages when incorrect information is entered or when a problem occurs while running the program.

The program handles the following situations:

- Missing files or incorrect file paths.
- Unsupported hashing algorithms.
- Missing saved hash files.
- No matching saved hash.
- Incorrect use of quiet mode.
- Attempting to save a hash into the original file.
- Permission errors and unexpected errors.

## Reflection

One of the more challenging parts of this assignment was getting the save and compare functions to work correctly with the command-line arguments. During testing, I had an issue with the saved hash file not being found. I fixed this by saving the original hash before running the comparison command. I also found it interesting how changing a small part of a text file could produce a completely different hash.

Working on this project helped me become more comfortable with Python, especially when working with files, functions, and command-line arguments. Since my college program focuses on networking and security, it was useful to see how hashing can be used to check file integrity. Overall, this assignment helped me improve my programming and troubleshooting skills
