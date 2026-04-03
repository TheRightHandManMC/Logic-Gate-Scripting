import re

# --- LGS templates ---
def compile_print(text):
    bits = [format(ord(c), '08b') for c in text]
    output = []
    for b in bits:
        output.append(f"PRINT_CHAR {b}")
    return output

def compile_add(a, b):
    a_bin = format(int(a), '08b')
    b_bin = format(int(b), '08b')
    return [
        f"LOAD_A {a_bin}",
        f"LOAD_B {b_bin}",
        "CALL ADDER8 -> RESULT"
    ]

# --- Main compiler ---
def compile_code(code):
    lines = code.strip().split("\n")
    output = []

    for line in lines:
        line = line.strip()

        # PRINT "TEXT"
        if line.startswith("PRINT"):
            match = re.match(r'PRINT\s+"(.+)"', line)
            if match:
                text = match.group(1)
                output.extend(compile_print(text))

        # ADD a b
        elif line.startswith("ADD"):
            parts = line.split()
            output.extend(compile_add(parts[1], parts[2]))

    return "\n".join(output)


# --- Example usage ---
code = '''
PRINT "HI"
ADD 5 3
'''

compiled = compile_code(code)
print(compiled)
