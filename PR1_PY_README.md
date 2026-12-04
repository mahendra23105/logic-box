# Logic Box

## Project
**Logic Box** is a menu-driven Python program with two features:
1. A right-aligned triangle pattern generator.
2. A number-range analyzer that reports whether each number is odd or even and calculates the sum of the range.

## Requirements
- Python 3.8 or later
- No third-party packages are required.

## How to run
1. Save `logic_box.py` to your computer.
2. Open a terminal or command prompt in that folder.
3. Run:

   ```bash
   python logic_box.py
   ```

   On some systems, use `python3 logic_box.py`.

## Menu options
- **1 — Generate pattern:** Enter a positive whole number of rows. The program prints a right-aligned triangle made of `*` characters.
- **2 — Analyze numbers:** Enter a start and end whole number. The program lists each number as odd or even and displays the inclusive sum.
- **3 — Exit:** Closes the program.

## Programming concepts demonstrated
- `for` and `while` loops
- Nested loops
- `range()` for generating number sequences
- `break` to stop the menu loop and to stop invalid pattern generation
- `continue` to return to the menu after an invalid choice
- `pass` as a no-operation placeholder and in a future-extension stub
- Input validation with `try` / `except`

## Assumptions
- The pattern row count must be a positive whole number.
- The number analyzer accepts whole numbers only.
- The start number must be less than or equal to the end number.
- The range is inclusive of both the start and end values.
- Negative values are permitted in the number analyzer.

## Files
- `logic_box.py` — Python source code.
- `README.md` — Project documentation and run instructions.
