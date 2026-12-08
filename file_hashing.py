import hashlib
import argparse
import os

def GenerateHash(FileName, Algorithm):
    with open(FileName, 'rb') as files:
        data = files.read()

    Result = hashlib.new(Algorithm, data)
    if Algorithm.startswith('shake'):
        return Result.hexdigest(32)
    return Result.hexdigest()

def SaveHash(HashFile, FileName, HashValue, Algorithm):
    with open(HashFile, 'a') as files:
        files.write(FileName + "," + Algorithm + "," + HashValue + "\n")

def CompareHash(HashFile, FileName, HashValue, Algorithm):
    SavedHash = None
    with open(HashFile, 'r') as files:
        for line in files:
            parts = line.strip().split(',')
            if len(parts) == 3 and parts[0] == FileName and parts[1] == Algorithm:
                SavedHash = parts[2]

    if SavedHash == None:
        print("Error: No saved", Algorithm, "hash for this file in", HashFile)
    elif SavedHash == HashValue:
        print("Hash values match. The file has not changed.")
    else:
        print("Hash values do not match. The file has been changed.")
        print("Saved hash:", SavedHash)

def ListAlgorithms():
    print("Supported hashing algorithms:")
    for name in sorted(hashlib.algorithms_available):
        print(name)

parser = argparse.ArgumentParser(description="File Hashing Tool")

parser.add_argument('file', type=str, nargs='?', help="Path of the file to hash")
parser.add_argument('-algorithm', type=str, default="sha256", help="Hashing algorithm (default: sha256)")
parser.add_argument('-save', type=str, help="Save the hash to this hashes file")
parser.add_argument('-compare', type=str, help="Compare the file with the hash saved in this hashes file")
parser.add_argument('-quiet', action='store_true', help="Do not display the hash")
parser.add_argument('-list', action='store_true', help="Show the supported hashing algorithms")

MyArgs = parser.parse_args()
Algorithm = MyArgs.algorithm.lower()

try:
    if MyArgs.list:
        ListAlgorithms()

    elif MyArgs.file == None:
        print("Error: Please enter a file to hash. Use -h for help.")

    elif not os.path.isfile(MyArgs.file):
        print("Error: The file", MyArgs.file, "was not found or is not a file.")

    elif MyArgs.compare and not os.path.isfile(MyArgs.compare):
        print("Error: The hashes file", MyArgs.compare, "was not found. Save a hash first with -save.")

    elif MyArgs.quiet and not MyArgs.save and not MyArgs.compare:
        print("Error: -quiet hides the hash, so also use -save or -compare.")

    else:
        HashValue = GenerateHash(MyArgs.file, Algorithm)
        FullPath = os.path.abspath(MyArgs.file)

        if not MyArgs.quiet:
            print("File:", MyArgs.file)
            print("Algorithm:", Algorithm)
            print("Hash:", HashValue)

        if MyArgs.compare:
            CompareHash(MyArgs.compare, FullPath, HashValue, Algorithm)

        if MyArgs.save:
            if FullPath == os.path.abspath(MyArgs.save):
                print("Error: Cannot save the hash into the file being hashed.")
            else:
                SaveHash(MyArgs.save, FullPath, HashValue, Algorithm)
                print("Hash saved to", MyArgs.save)

except ValueError:
    print("Error:", Algorithm, "is not a supported algorithm. Use -list to see them.")

except PermissionError:
    print("Error: Permission denied. The file may be open in another program.")

except:
    print("Error: Something went wrong.")
