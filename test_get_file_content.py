# Testing our get_file_content function
from functions.get_file_content import get_file_content

result = get_file_content("calculator", "lorem.txt")
print(f"lorem.txt length: {len(result)}")
print(f"lorem.txt truncated: {'truncated' in result}")

fp = 'main.py'
result = get_file_content("calculator", fp)
print(f'{fp} length: {len(result)}')
print(f'{fp} truncated: {"truncated" in result}')
if 'truncated' not in result:
    print(f'{fp} content: {result}')

fp = 'pkg/calculator.py'
result = get_file_content("calculator", fp)
print(f'{fp} length: {len(result)}')
print(f'{fp} truncated: {"truncated" in result}')
if 'truncated' not in result:
    print(f'{fp} content: {result}')

fp = '/bin/cat'
result = get_file_content("calculator", fp)
print(f'{fp} length: {len(result)}')
print(f'{fp} truncated: {"truncated" in result}')
if 'truncated' not in result:
    print(f'{fp} content: {result}')

fp = 'pkg/does_not_exist.py'
result = get_file_content("calculator", fp)
print(f'{fp} length: {len(result)}')
print(f'{fp} truncated: {"truncated" in result}')
if 'truncated' not in result:
    print(f'{fp} content: {result}')

# get_file_content("calculator", "pkg/calculator.py")
# get_file_content("calculator", "/bin/cat") # (this should return an error string)
# get_file_content("calculator", "pkg/does_not_exist.py") # (this should return an error string)
