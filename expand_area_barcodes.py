import re
import sys

def main():
    if len(sys.argv) < 2:
        print("Usage: python repeat_html.py <filename.html>", file=sys.stderr)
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
            repeated_sections.append(block.replace(template_id, current_id))

        return "\n\n".join(repeated_sections)

    output = pattern.sub(expand_block, content)
    print(output)

if __name__ == "__main__":
    main()

