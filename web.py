import streamlit as st
import functions

todos_list = functions.get_todos()

def add_todo():
    todo_local = st.session_state["new_todo"] + "\n"
    todos_list.append(todo_local)
    functions.write_todos(todos_list)

st.title('My To-do App')
st.write("This is an app to increase productivity")
for index, todo in enumerate(todos_list):
    checkbox = st.checkbox(todo, key=todo)
    if checkbox:
        todos_list.pop(index)
        functions.write_todos(todos_list)
        del st.session_state[todo]
        st.rerun()

st.text_input(label="", placeholder="Add a new todo...",
    on_change=add_todo, key="new_todo")