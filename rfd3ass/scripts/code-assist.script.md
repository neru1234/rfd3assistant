# Code Assistant Script

## Purpose
This script helps developers with coding tasks and Test-Driven Development (TDD) practices.

## How to Use
1. Provide a description of the coding task
2. The script will generate code and test cases
3. Use the generated code as a starting point
4. Refine and adapt the code to your specific needs

## Workflow

### Step 1: Define the Coding Task
```
Define the coding task:
<task_description>
```

### Step 2: Generate Test Cases
```
Generate test cases for the task:
<task_description>
```

### Step 3: Generate Code Implementation
```
Generate code implementation for the task:
<task_description>
```

### Step 4: Refine the Implementation
```
Refine the implementation based on test results:
<test_results>
```

## Example

### Task Description
Create a function that reverses a string without using built-in reverse functions.

### Test Cases
```python
def test_reverse_string():
    # Test case 1: Empty string
    assert reverse_string("") == ""
    
    # Test case 2: Single character string
    assert reverse_string("a") == "a"
    
    # Test case 3: Multiple character string
    assert reverse_string("hello") == "olleh"
    
    # Test case 4: String with spaces
    assert reverse_string("hello world") == "dlrow olleh"
    
    # Test case 5: String with special characters
    assert reverse_string("hello@world!") == "!dlrow@olleh"
```

### Code Implementation
```python
def reverse_string(s):
    reversed_str = ""
    for char in s:
        reversed_str = char + reversed_str
    return reversed_str
```

### Refinement
The implementation looks good. Consider using a more efficient approach for very long strings, such as using a list to build the reversed string and then joining it at the end.