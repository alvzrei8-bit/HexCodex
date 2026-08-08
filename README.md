# HexCodex

**Bidirectional Hex Encoder/Decoder with Detailed Analysis**

A lightweight Python utility that translates between text and hexadecimal, with step-by-step byte breakdown, ASCII detection, and equivalent Python code generation. Modeled after the Brainfuck-Translator tool.

## Features

- **Encode text to hex** — Convert any text string to hexadecimal representation
- **Decode hex to English** — Translate hex back to readable text with detailed byte-by-byte analysis
- **ASCII detection** — Automatically detects and displays printable ASCII messages
- **Python code generation** — Outputs equivalent Python code for the decoded hex
- **Flexible input** — Accepts hex strings, files, or stdin; handles `0x` prefixes, spaces, colons, commas
- **Multiple output modes** — `--english-only` or `--python-only` flags to customize output

## Requirements

- Python 3.7+
- No external dependencies

## Installation

```bash
git clone https://github.com/alvzrei8-bit/HexCodex/
cd hexcodex
```

## Usage

### Encode Text to Hex

```bash
python3 hexcodex.py encode "Hello, World!"
```

Output:
```
48656c6c6f2c20576f726c6421
```

### Decode Hex to Text

```bash
python3 hexcodex.py decode 48656c6c6f2c20576f726c6421
```

Output:
```
Input hex: 48656c6c6f2c20576f726c6421
Byte count: 13

Step-by-step byte breakdown:
  byte 0: 0x48 = 72 (decimal) -> 'H'
  byte 1: 0x65 = 101 (decimal) -> 'e'
  byte 2: 0x6c = 108 (decimal) -> 'l'
  byte 3: 0x6c = 108 (decimal) -> 'l'
  byte 4: 0x6f = 111 (decimal) -> 'o'
  byte 5: 0x2c = 44 (decimal) -> ','
  byte 6: 0x20 = 32 (decimal) -> ' '
  byte 7: 0x57 = 87 (decimal) -> 'W'
  byte 8: 0x6f = 111 (decimal) -> 'o'
  byte 9: 0x72 = 114 (decimal) -> 'r'
  byte 10: 0x6c = 108 (decimal) -> 'l'
  byte 11: 0x64 = 100 (decimal) -> 'd'
  byte 12: 0x21 = 33 (decimal) -> '!'

Detected printable ASCII: "Hello, World!"
Big-endian integer: 5735816763073854918203775149089

----------------------------------------

hex_str = "48656c6c6f2c20576f726c6421"
data = bytes.fromhex(hex_str)
print(data)
print(list(data))
print(data.decode('ascii', errors='replace'))
```

### Decode Hex (English Only)

```bash
python3 hexcodex.py decode 48656c6c6f2c20576f726c6421 --english-only
```

### Decode Hex (Python Code Only)

```bash
python3 hexcodex.py decode 48656c6c6f2c20576f726c6421 --python-only
```

### Read from File

```bash
python3 hexcodex.py encode myfile.txt
python3 hexcodex.py decode hexdata.txt
```

### Read from Stdin

```bash
echo "Secret Message" | python3 hexcodex.py encode -
echo "48656c6c6f" | python3 hexcodex.py decode - --english-only
```

### Hex Format Support

The decoder is flexible with hex input formatting:

```bash
python3 hexcodex.py decode "48 65 6c 6c 6f"        # spaces
python3 hexcodex.py decode "48:65:6c:6c:6f"        # colons
python3 hexcodex.py decode "0x48,0x65,0x6c,0x6c"   # 0x prefix with commas
python3 hexcodex.py decode "0x48656c6c6f"          # single 0x prefix
```

## Examples

### Example 1: Encode and Decode

```bash
$ python3 hexcodex.py encode "Python"
5079746870
$ python3 hexcodex.py decode 5079746870 --english-only
Input hex: 5079746870
Byte count: 6

Step-by-step byte breakdown:
  byte 0: 0x50 = 80 (decimal) -> 'P'
  byte 1: 0x79 = 121 (decimal) -> 'y'
  byte 2: 0x74 = 116 (decimal) -> 't'
  byte 3: 0x68 = 104 (decimal) -> 'h'
  byte 4: 0x6f = 111 (decimal) -> 'o'
  byte 5: 0x6e = 110 (decimal) -> 'n'

Detected printable ASCII: "Python"
Big-endian integer: 1885433840
```

### Example 2: Binary Data

```bash
$ python3 hexcodex.py decode deadbeef
Input hex: deadbeef
Byte count: 4

Step-by-step byte breakdown:
  byte 0: 0xde = 222 (decimal) -> non-printable
  byte 1: 0xad = 173 (decimal) -> non-printable
  byte 2: 0xbe = 190 (decimal) -> non-printable
  byte 3: 0xef = 239 (decimal) -> non-printable

Rendering: "...."
Big-endian integer: 3735928559
```

## Command Reference

### `encode`

Converts text to hexadecimal.

```bash
python3 hexcodex.py encode <text>
```

**Arguments:**
- `<text>` — Text to encode (literal string, file path, or `-` for stdin)

**Output:**
- Hexadecimal representation (one per line)

### `decode`

Converts hexadecimal to text with detailed analysis.

```bash
python3 hexcodex.py decode <hex> [--english-only] [--python-only]
```

**Arguments:**
- `<hex>` — Hex string to decode (literal string, file path, or `-` for stdin)

**Options:**
- `--english-only` — Show only the English breakdown
- `--python-only` — Show only the generated Python code

**Output:**
- Detailed byte-by-byte breakdown
- Detected ASCII message (if applicable)
- Big-endian integer representation
- Equivalent Python code (unless `--english-only` is used)

## How It Works

1. **Encoding:** Converts text to UTF-8 bytes, then to hex representation
2. **Decoding:** Parses hex input (flexible format), converts to bytes
3. **Analysis:** For each byte, displays hex, decimal, and ASCII character (if printable)
4. **Detection:** Identifies if all bytes form a valid ASCII string
5. **Code Generation:** Produces Python code to recreate the byte sequence

## Limitations

- Hex strings must have an even number of digits (pairs of bytes)
- Decode mode caps execution reasoning at ~200,000 bytes (for performance)
- Non-ASCII UTF-8 sequences will display best-effort rendering

## License

Apache License 3.0

## Contributing

Issues, forks, and pull requests welcome! Found a bug or have a feature request? Open an issue.

## Author

Created as a Python utility inspired by the [Brainfuck-Translator](https://github.com/alvzrei8-bit/Brainfuck-Translator).
