#!/usr/bin/env python3

input_file = "/Users/thunder/MainCodeBase/Career/DSAGroupMap/format_data.txt"
output_file = "/Users/thunder/MainCodeBase/Career/DSAGroupMap/formatted_output.txt"

with open(input_file, 'r', encoding='utf-8') as f:
    content = f.read()

# Replace literal \n with actual newlines
formatted_content = content.replace('\\n', '\n')

# Write to output file
with open(output_file, 'w', encoding='utf-8') as f:
    f.write(formatted_content)

# Also print to console
# print(formatted_content)
# print(f"\n✓ Formatted output saved to: {output_file}")

# if __name__ = "__main__":
