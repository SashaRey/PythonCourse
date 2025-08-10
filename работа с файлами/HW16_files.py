# 1
def file_to_string(filename):
    with open(filename, "r") as f:
        return f.read()
# print(file_to_string("input.txt"), end ='\n')

# 2
def return_first_string(filename):
    with open(filename, 'r') as f:
        return f.readline()
# print(return_first_string("input.txt"), end = '\n')

# 3
def file_to_list1(filename):
    with open(filename, 'r') as f:
        return f.readlines()
# print(file_to_list1("input.txt"), end = '\n')

#4
def file_to_list2(filename):
    with open(filename, 'r') as f:
        return [line.rstrip() for line in f]
# print(file_to_list2("input.txt"))

#5
def print_all(filename):
    with open(filename, 'r') as f:
        for line in f:
            print(line, end='')
# print_all("input.txt")

#6
def return_concatinated_string(filename):
    with open(filename, "r") as f:
        return " ".join(line.rstrip() for line in f)
# print(return_concatinated_string("input.txt"))


#7
def delete_end(string):
    return string.rstrip(" \n\t")
# print(delete_end("Tabulation    ")+"1")

#8
def delete_completion_sign(string):
    return string.rstrip("!?.")
# print(delete_completion_sign("Hello world!!!?."))

# 9
def write_to_file1(filename, string):
    with open(filename, 'a') as f:
        f.write(f"{string}")

# write_to_file1("input.txt", "C#")

# 10
def write_to_file2(filename, string):
    with open(filename, 'a') as f:
        f.write(f"{string}\n")

# write_to_file2("input.txt", "C--")

# 11
def writeLines(filename, lines):
    with open(filename, 'a') as f:
        f.writelines(lines)
# writeLines("input.txt", ["Java\n", "Ruby\n", "Go\n"])

# 12
def copyData(filename1, filename2):
    with open(filename1, 'r') as file1:
        with open(filename2, 'w') as file2:
            for line in file1:
                print(line, file= file2, end='')
copyData("input.txt", "output.txt")

# 13

def moveData(filename1, filename2):
    with open(filename1, 'r', encoding='utf8') as file1:
        with open(filename2, 'w', encoding='utf8') as file2:
            for line in file1:
                if line.startswith("hello") and line.endswith("world\n"):
                    print(line, file=file2, end='\n')
moveData("input.txt", "task13.txt")

# 14
def returnDict(filename):
    with open (filename, 'r', encoding='utf8') as f:
        info = {}
        x = f.readline()
        for line in f:
            l = line.split()
            info[l[0]] = (l[1], l[2])
            
    return info
print(returnDict("pets.txt"))