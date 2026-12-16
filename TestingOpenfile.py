with open("output.txt", "w") as f: 
    f.write("Line 1\nLine 2\nLine 3") 
with open("output.txt", "r") as f: 
    content = f.read()