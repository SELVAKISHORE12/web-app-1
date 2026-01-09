def todo_g(filepath="todo.txt"):
    """read the functions"""
    with open(filepath,"r") as good_file:
        todo_new=good_file.readlines()
    return todo_new
def write_todo(todo_arc,filepath="todo.txt"):
    """write the functiond"""
    with open(filepath,"w") as good:
        good.writelines(todo_arc)





if __name__ == "__main__":
    print("hello")