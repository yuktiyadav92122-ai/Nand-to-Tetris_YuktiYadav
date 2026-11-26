
import sys

# Hack Assembly instruction tables

DEST = {
    "": "000", "M": "001", "D": "010", "MD": "011","DM": "011",
    "A": "100", "AM": "101", "AD": "110", "AMD": "111"
}

JUMP = {
    "": "000", "JGT": "001", "JEQ": "010", "JGE": "011",
    "JLT": "100", "JNE": "101", "JLE": "110", "JMP": "111"
}

COMP = {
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

SYMBOLS = {
    "SP": 0, "LCL": 1, "ARG": 2, "THIS": 3, "THAT": 4,
    "SCREEN": 16384, "KBD": 24576
}

for i in range(16):
    SYMBOLS[f"R{i}"] = i


def clean_lines(filename):
    instructions = []

    with open(filename, "r") as file:
        for line_number, line in enumerate(file, 1):
            line = line.split("//")[0].strip()

            if line:
                instructions.append((line, line_number))

    return instructions


def first_pass(instructions):
    rom_address = 0

    for line, line_number in instructions:
        if line.startswith("(") and line.endswith(")"):
            label = line[1:-1]

            if not label or label in SYMBOLS:
                raise ValueError(
                    f"Line {line_number}: Invalid or duplicate label '{label}'"
                )

            SYMBOLS[label] = rom_address
        else:
            rom_address += 1


def second_pass(instructions):
    output = []
    next_variable = 16

    for line, line_number in instructions:

        try:
            if line.startswith("(") and line.endswith(")"):
                continue

            if line.startswith("@"):
                symbol = line[1:]

                if not symbol:
                    raise ValueError("Missing address")

                if symbol.isdigit():
                    address = int(symbol)
                else:
                    if symbol not in SYMBOLS:
                        SYMBOLS[symbol] = next_variable
                        next_variable += 1

                    address = SYMBOLS[symbol]

                if not 0 <= address <= 32767:
                    raise ValueError("Address out of range")

                binary = format(address, "016b")

            else:
                dest = ""
                jump = ""

                if "=" in line:
                    dest, line = line.split("=", 1)

                if ";" in line:
                    comp, jump = line.split(";", 1)
                else:
                    comp = line

                if dest not in DEST:
                    raise ValueError("Invalid destination")

                if comp not in COMP:
                    raise ValueError("Invalid computation")

                if jump not in JUMP:
                    raise ValueError("Invalid jump")

                binary = "111" + COMP[comp] + DEST[dest] + JUMP[jump]

            output.append(binary)

        except ValueError as error:
            raise ValueError(f"Line {line_number}: {error}")

    return output


def assemble(filename):
    instructions = clean_lines(filename)
    first_pass(instructions)
    machine_code = second_pass(instructions)

    output_file = filename.rsplit(".", 1)[0] + ".hack"

    with open(output_file, "w") as file:
        file.write("\n".join(machine_code) + "\n")

    print("Assembly successful!")
    print("Output:", output_file)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python assembler.py filename.asm")
    else:
        try:
            assemble(sys.argv[1])
        except (ValueError, OSError) as error:
            print("Assembler Error:", error)
