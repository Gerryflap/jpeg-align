import os
import sys

from multidict import MultiDict

raw_filenames = {".ORF", ".ORI", ".CR2", ".DNG", ".CR3"}
img_filenames = {".JPG", ".JPEG", ".jpg", ".jpeg"}

def main():
    if len(sys.argv) != 2:
        pname = sys.argv[0]
        print(f"Wrong number of arguments!\n Usage: {pname} <directory>")
        exit(-1)
    directory = sys.argv[1]

    if not os.path.exists(directory):
        print(f"Directory {directory} does not exist!")
        exit(-1)

    if not os.path.isdir(directory):
        print(f"Path {directory} does exist, but is not a directory. Please give a directory.")
        exit(-1)

    print(f"Aligning jpegs and raw files in directory {directory}")
    fnames = os.listdir(directory)

    img_files = MultiDict()
    raw_files = MultiDict()
    for filename in fnames:
        name, ext = os.path.splitext(filename)

        if ext in raw_filenames:
            raw_files[name] = filename
        elif ext in img_filenames:
            img_files[name] = filename

    okay_names = 0
    to_delete = []
    for name in raw_files.keys():
        for filename in raw_files.getall(name):
            if not name in img_files:
                to_delete.append(filename)
            else:
                okay_names += 1

    print("Found %d names that have one or more raw and one or more jpeg files" % okay_names)
    print("Found %d raw files without a jpeg:" % len(to_delete))
    for filename in to_delete:
        print(f"\t{filename}")

    c = input("Do you want to delete these files? [y/N]: ")
    if c == "y" or c ==  "Y":
        for filename in to_delete:
            os.remove(os.path.join(directory, filename))
        print("Deleted %d files" % len(to_delete))
    else:
        print("Exiting...")



if __name__ == "__main__":
    main()
