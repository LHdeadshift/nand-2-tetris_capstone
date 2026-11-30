import sys

# built-in symbols
default_syms = {
    "R0": 0, "R1": 1, "R2": 2, "R3": 3, "R4": 4, "R5": 5, "R6": 6, "R7": 7,
    "R8": 8, "R9": 9, "R10": 10, "R11": 11, "R12": 12, "R13": 13, "R14": 14, "R15": 15,
    "SP": 0, "LCL": 1, "ARG": 2, "THIS": 3, "THAT": 4,
    "SCREEN": 16384, "KBD": 24576
}

comp_map = {
    "0": "0101010", "1": "0111111", "-1": "0111010",
    "D": "0001100", "A": "0110000", "M": "1110000",
    "!D": "0001101", "!A": "0110001", "!M": "1110001",
    "-D": "0001111", "-A": "0110011", "-M": "1110011",
    "D+1": "0011111", "A+1": "0110111", "M+1": "1110111",
    "D-1": "0001110", "A-1": "0110010", "M-1": "1110010",
    "D+A": "0000010", "D+M": "1000010",
    "D-A": "0010011", "D-M": "1010011",
    "A-D": "0000111", "M-D": "1000111",
    "D&A": "0000000", "D&M": "1000000",
    "D|A": "0010101", "D|M": "1010101"
}

dest_map = {
    "": "000", "M": "001", "D": "010", "MD": "011", "DM": "011",
    "A": "100", "AM": "101", "MA": "101", "AD": "110", "DA": "110",
    "AMD": "111", "ADM": "111"
}

jump_map = {
    "": "000", "JGT": "001", "JEQ": "010", "JGE": "011",
    "JLT": "100", "JNE": "101", "JLE": "110", "JMP": "111"
}


def valid_symbol(name):
    if name == "" or name[0].isdigit():
        return False
    for c in name:
        if not (c.isalnum() or c in "_.$:"):
            return False
    return True


def assemble_file(path):
    f = open(path, "r")
    lines = f.readlines()
    f.close()

    symbols = dict(default_syms)
    prog_lines = []
    rom_count = 0

    # Pass 1: strip comments and record labels
    for idx in range(len(lines)):
        line_no = idx + 1
        s = lines[idx]
        if "//" in s:
            s = s[:s.index("//")]
        s = s.strip().replace(" ", "").replace("\t", "")
        if s == "":
            continue

        if s[0] == "(" or s[-1] == ")":
            if not (s[0] == "(" and s[-1] == ")") or not valid_symbol(s[1:-1]):
                print("Line " + str(line_no) + ": invalid instruction")
                return
            symbols[s[1:-1]] = rom_count
        else:
            prog_lines.append((line_no, s))
            rom_count += 1

    # Pass 2: convert lines to 16-bit binary
    # Extra feature for K = 67 (67 % 3 = 1): print clear error message with line number
    ram_next = 16
    result = []

    for line_no, cmd in prog_lines:
        if cmd[0] == "@":
            part = cmd[1:]
            if part.isdigit():
                num = int(part)
                if num > 32767:
                    print("Line " + str(line_no) + ": invalid instruction")
                    return
            elif valid_symbol(part):
                if part not in symbols:
                    symbols[part] = ram_next
                    ram_next += 1
                num = symbols[part]
            else:
                print("Line " + str(line_no) + ": invalid instruction")
                return
            result.append(bin(num)[2:].zfill(16))
        else:
            dest = ""
            comp = cmd
            jump = ""
            if "=" in comp:
                arr = comp.split("=")
                if len(arr) != 2 or arr[0] == "":
                    print("Line " + str(line_no) + ": invalid instruction")
                    return
                dest, comp = arr[0], arr[1]
            if ";" in comp:
                arr = comp.split(";")
                if len(arr) != 2 or arr[1] == "":
                    print("Line " + str(line_no) + ": invalid instruction")
                    return
                comp, jump = arr[0], arr[1]

            if dest not in dest_map or comp not in comp_map or jump not in jump_map:
                print("Line " + str(line_no) + ": invalid instruction")
                return

            bits = "111" + comp_map[comp] + dest_map[dest] + jump_map[jump]
            result.append(bits)

    out_path = path.replace(".asm", ".hack")
    out = open(out_path, "w")
    for b in result:
        out.write(b + "\n")
    out.close()
    print("Generated", out_path)


if len(sys.argv) < 2:
    print("Usage: python3 assembler.py <file.asm>")
else:
    assemble_file(sys.argv[1])
