files = ["file1.txt", "file2.txt"]
try:
    with open("merged.txt", "w") as mf:
        for f in files: 
            mf.write(open(f).read() + "\n"); print(f"{f} found")
    print("Files successfully merged")
except FileNotFoundError as e: 
    print(f"File not found: {e.filename}")