
file1 = "file1.txt"
file2 = "file2.txt"
merged_file = "merged.txt"

try:
    
    with open(file1, 'r') as f1:
        content1 = f1.read()


    with open(file2, 'r') as f2:
        content2 = f2.read()

    
    with open(merged_file, 'w') as mf:
        mf.write(content1)
        mf.write("\n")  
        mf.write(content2)

    print("Files merged successfully into", merged_file)

except FileNotFoundError as e:
    print(f"Error: {e.filename} not found.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")