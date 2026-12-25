from pathlib import Path
import os

print("press 1 for creating the file")
print("press 2 for reading the file")
print("press 3 for updating the file")
print("press 4 for deleting the file")


a = int(input("\n choose, what you want to do :-> "))

# create file
def creat_file():
    try:
        name = input("crate your file name:-> ")
        path = Path(name)
        if not path.exists():
            with open(path, "w") as fs:
                content = input("Write your content here:-> ")
                fs.write(content)
                print("content saved")
        else:
            print("file name already exist")
    except Exception as err:
        print(f"something went wrong {err}")

# read file
def read_file():
    try:
        name = input("which file do you want to read-> ")
        path = Path(name)
        if path.exists(): 
            with open(path, "r") as fs:
                content = fs.read()
                print(f"\n This is your content-> {content} ")
        else:
            print("provided file name not exists")
    except Exception as err:
        print(f"something went wrong {err}")

# update file
def update_file():
    try:
        name = input("what is your file name-> ")
        path = Path(name)

        if path.exists():
            print("operations are listed below")
            print("Press 1 for Rename file name")
            print("Press 2 for writing something inside file")
            print("Press 3 for overwriting the content")

            choose = int(input("Enter your given operations"))

            if choose == 1:
                newName = input("Enter your new file name ")
                newPath = Path(newName)
                if not newPath.exists():
                    path.rename(newPath)
                    print("file created successfully")
                else:
                    print("file already exists")

            elif choose == 2:
                with open(path, "a") as fs:
                    content = input("write your text here-> ")
                    fs.write("\n" + content)
                    print("content successfully append")

            elif choose == 3:
                with open(path, "w") as fs:
                    content = input("write your text here-> ")
                    fs.write("\n" + content)
                    print("overwritten successfully")
    except Exception as err:
        print(f"something went wrong {err}")

# delete file  
def delete_file():
    try:
        name = input("which file do you want to delete-> ")
        path = Path(name)
        if path.exists():
            os.remove(path)
            print("file deleted successfully")
        else:
            print("file does not exist")
    except Exception as err:
        print(f"something went wrong {err}")

if a == 1:
    creat_file()

if a == 2:
    read_file()

if a == 3:
    update_file()

if a == 4:
    delete_file() 
