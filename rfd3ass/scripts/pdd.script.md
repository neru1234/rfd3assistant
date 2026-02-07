# Prompt-Driven Development (PDD) Script

## Purpose
This script helps developers practice Prompt-Driven Development, a methodology where prompts are used to guide the development process.

## How to Use
1. Provide a clear description of the feature or functionality you want to implement
2. The script will generate a comprehensive implementation plan
3. Follow the plan to implement the feature
4. Use the script to verify and refine the implementation

## Workflow

### Step 1: Define the Feature
```
Define the feature you want to implement:
<feature_description>
```

### Step 2: Generate Implementation Plan
```
Generate an implementation plan for the feature:
<feature_description>
```

### Step 3: Implement the Feature
```
Implement the feature according to the plan:
<plan>
```

### Step 4: Verify the Implementation
```
Verify the implementation:
<implementation>
```

### Step 5: Refine the Implementation
```
Refine the implementation based on verification:
<verification_results>
```

## Example

### Feature Description
Create a function that calculates the Fibonacci sequence up to a given number.

### Implementation Plan
1. Define the function signature
2. Implement the base cases
3. Implement the recursive case
4. Add error handling
5. Test the function

### Implementation
```python
def fibonacci(n):
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    else:
        sequence = [0, 1]
        while len(sequence) < n:
            next_number = sequence[-1] + sequence[-2]
            sequence.append(next_number)
        return sequence
```

### Verification
```
Test cases:
1. fibonacci(0) should return []
2. fibonacci(1) should return [0]
3. fibonacci(2) should return [0, 1]
4. fibonacci(5) should return [0, 1, 1, 2, 3]
5. fibonacci(10) should return [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
```

### Refinement
The implementation looks good. Consider adding memoization for better performance with large inputs.