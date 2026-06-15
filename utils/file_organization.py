import re
import os

def extract_number(string_with_trailing_number):
    string_with_number_no_extension = os.path.splitext(string_with_trailing_number)[0]
    match = re.search(r'(\d+)$', string_with_number_no_extension)
    return int(match.group(1)) if match else float('inf')  # Use inf to push invalid files to the end
