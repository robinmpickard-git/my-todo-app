FILEPATH = "todos.txt"

def get_todos(filename=FILEPATH ):
    """ Returns a list of todos from a text file"""
    with open(filename, "r") as file_local:
        todos_local = file_local.readlines()
    return todos_local


def write_todos(todos_list, filename=FILEPATH):
    """ Writes a list of todos to a text file"""
    with open(filename, 'w') as file_local:
        file_local.writelines(todos_list)