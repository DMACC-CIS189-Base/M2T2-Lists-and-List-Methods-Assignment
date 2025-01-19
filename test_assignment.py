import pytest
import ast
import importlib

def get_ast_tree(filename):
    with open(filename, 'r') as file:
        code = file.read()
    return ast.parse(code)

def has_variable(tree, variable_name, variable_type):
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id == variable_name:
                    return isinstance(node.value, variable_type)
    return False

def has_method_call(tree, method_name):
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
            if node.func.attr == method_name:
                return True
    return False

def test_list_one_exists():
    tree = get_ast_tree('assignment.py')
    assert has_variable(tree, 'list_one', ast.List), "DMACC Student: list_one does not exist or is not a list."

def test_append_method():
    tree = get_ast_tree('assignment.py')
    assert has_method_call(tree, 'append'), "DMACC Student: the append() method did not appear to be called."

def test_copy_method():
    tree = get_ast_tree('assignment.py')
    assert has_method_call(tree, 'copy'), "DMACC Student: the copy() method did not appear to be called."

def test_index_method():
    tree = get_ast_tree('assignment.py')
    assert has_method_call(tree, 'index'), "DMACC Student: the index() method did not appear to be called."

def test_count_method():
    tree = get_ast_tree('assignment.py')
    assert has_method_call(tree, 'count'), "DMACC Student: the count() method did not appear to be called."

def test_insert_method():
    tree = get_ast_tree('assignment.py')
    assert has_method_call(tree, 'insert'), "DMACC Student: the insert() method did not appear to be called."

def test_remove_method():
    tree = get_ast_tree('assignment.py')
    assert has_method_call(tree, 'remove'), "DMACC Student: the remove() method did not appear to be called."

def test_reverse_method():
    tree = get_ast_tree('assignment.py')
    assert has_method_call(tree, 'reverse'), "DMACC Student: the reverse() method did not appear to be called."

def test_sort_method():
    tree = get_ast_tree('assignment.py')
    assert has_method_call(tree, 'sort'), "DMACC Student: the sort() method did not appear to be called."

def test_clear_method():
    tree = get_ast_tree('assignment.py')
    assert has_method_call(tree, 'clear'), "DMACC Student: the clear() method did not appear to be called."

if __name__ == "__main__":
    pytest.main()