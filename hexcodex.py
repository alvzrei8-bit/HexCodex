import sys, argparse, os

def clean_hex(raw: str) -> str:
    raw = raw.strip()
    cleaned = []
    for tok in raw.replace(",", " ").replace(":", " ").replace("\n", " ").split():
        if tok.lower().startswith("0x"):
            tok = tok[2:]
        cleaned.append(tok)
    hex_str = "".join(cleaned)
    if len(hex_str) % 2 != 0:
        raise ValueError("Odd number of hex digits")
    try:
        int(hex_str, 16)
    except ValueError:
        raise ValueError("Invalid hex characters")
    return hex_str.lower()

def load_input(arg: str) -> str:
    if arg == "-":
        return sys.stdin.read()
    if os.path.isfile(arg):
        return open(arg).read()
    return arg

def printable_string(data: bytes) -> str:
    return "".join(chr(b) if 32 <= b < 127 else "." for b in data)

def detect_ascii_message(data: bytes) -> str | None:
    try:
        text = data.decode("ascii")
        if all(32 <= ord(c) < 127 or c in "\r\n\t" for c in text):
            return text
    except:
        pass
    return None

def english_translation(hex_str: str, data: bytes) -> str:
    lines = [f"Input hex: {hex_str}", f"Byte count: {len(data)}", "", "Step-by-step byte breakdown:"]
    for i, b in enumerate(data):
        ch = chr(b) if 32 <= b < 127 else None
        desc = f"byte {i}: 0x{b:02x} = {b} (decimal)" + (f" -> '{ch}'" if ch else " -> non-printable")
        lines.append(f"  {desc}")
    lines.append("")
    ascii_msg = detect_ascii_message(data)
    if ascii_msg:
        lines.append(f'Detected printable ASCII: "{ascii_msg}"')
    else:
        lines.append(f'Rendering: "{printable_string(data)}"')
    lines.append(f"Big-endian integer: {int(hex_str, 16)}")
    return "\n".join(lines)

def python_translation(hex_str: str) -> str:
    return f'''hex_str = "{hex_str}"
data = bytes.fromhex(hex_str)
print(data)
print(list(data))
print(data.decode('ascii', errors='replace'))'''


def main():
    parser = argparse.ArgumentParser(description="Hex translator & encoder/decoder")
    subparsers = parser.add_subparsers(dest="mode", help="Mode")
    
    decode_parser = subparsers.add_parser("decode", help="Decode hex to text/English")
    decode_parser.add_argument("input")
    decode_parser.add_argument("--english-only", action="store_true")
    decode_parser.add_argument("--python-only", action="store_true")
    
    encode_parser = subparsers.add_parser("encode", help="Encode text to hex")
    encode_parser.add_argument("text")
    
    args = parser.parse_args()
    
    if args.mode == "encode":
        try:
            text = load_input(args.text)
            hex_str = text.encode("utf-8").hex()
            print(hex_str)
        except Exception as e:
            print(f"Error: {e}", file=sys.stderr)
            sys.exit(1)
    elif args.mode == "decode":
        try:
            hex_str = clean_hex(load_input(args.input))
            data = bytes.fromhex(hex_str)
        except ValueError as e:
            print(f"Error: {e}", file=sys.stderr)
            sys.exit(1)
        
        show_eng = not args.python_only
        show_py = not args.english_only
        
        if show_eng:
            print(english_translation(hex_str, data))
        if show_eng and show_py:
            print("\n" + "-" * 40 + "\n")
        if show_py:
            print(python_translation(hex_str))
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
  
