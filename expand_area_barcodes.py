import re
import sys

START_B = "\u00cc"  # Code 128 Start B (value 104)
STOP = "\u00ce"     # Code 128 Stop (value 106)


def char_to_value(ch):
    """Libre Barcode 128 character -> Code 128 value."""
    code = ord(ch)
    return code - 32 if code < 127 else code - 100


def value_to_char(value):
    """Code 128 value -> Libre Barcode 128 character."""
    return chr(value + 32) if value < 95 else chr(value + 100)


def fix_checksums(text):
    """Recompute the check character (just before Stop) of each barcode string."""
    def repl(m):
        data = m.group(1)
        total = 104 + sum(i * char_to_value(c) for i, c in enumerate(data, 1))
        return START_B + data + value_to_char(total % 103) + STOP

    return re.sub(START_B + r"([^" + STOP + r"\n]*?)[^" + STOP + r"\n]" + STOP, repl, text)


def main():
    if len(sys.argv) < 2:
        print("Usage: python expand_area_barcodes.py <filename.html>", file=sys.stderr)
        sys.exit(1)

    filepath = sys.argv[1]
    
    

    with open(filepath, "r", encoding="utf-8") as file:
        content = file.read()

    # Matches <!-- BEGIN REPEAT: 101..109 --> ... <!-- END REPEAT... -->
    pattern = re.compile(
        r"<!-- BEGIN REPEAT:\s*(\d+)\.\.(\d+)\s*-->\s*([\s\S]*)<!-- END REPEAT.*",
        re.DOTALL | re.IGNORECASE
    )

    def expand_block(match):
        start_str = match.group(1)    # e.g., "101"
        
        end_str = match.group(2)      # e.g., "109"
        
        block = match.group(3)        # The HTML inside the comments
        

        width = len(start_str)        # Preserves leading zeros (4 digits)
        start_num = int(start_str)
        end_num = int(end_str)
        template_id = f"{start_str}"

        repeated_sections = []
        for num in range(start_num, end_num + 1):
            current_id = f"{num:0{width}d}"
            repeated_sections.append(fix_checksums(block.replace(template_id, current_id)))

        return "\n\n".join(repeated_sections)

    output = pattern.sub(expand_block, content)
    print(output)

if __name__ == "__main__":
    main()

