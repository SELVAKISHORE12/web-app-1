import function
import streamlit as sl
todo=function.todo_g()
def add_ele():
    todoss=sl.session_state["new"] + "\n"
    todo.append(todoss)
    function.write_todo(todo)

todo=function.todo_g()
sl.title("todo-app")
sl.subheader("to mkae a remainder")
sl.write("easy understanding")
for index,todos in enumerate(todo):
    box=sl.checkbox(todos,key=todos)
    if box:
        todo.pop(index)
        function.write_todo(todo)
        del sl.session_state[todos]
        sl.rerun()

sl.text_input(label="enter the todo",placeholder="todos",on_change=add_ele,key="new")

sl.session_state