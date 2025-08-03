"""
Key differences from print():

No automatic newline: print() adds a newline character (\n) by default at the end of its output, while sys.stdout.write() does not. You have to explicitly add \n if you want a new line.

Only accepts strings: sys.stdout.write() can only write strings. If you want to print a number or another data type, you need to convert it to a string first (e.g., sys.stdout.write(str(123))). print() automatically handles this conversion.

Returns number of characters written: sys.stdout.write() returns the number of characters it successfully wrote, whereas print() returns None.

Performance: For very high-volume output, sys.stdout.write() can sometimes be slightly faster because it avoids some of the overhead of print()'s formatting and argument handling. However, for most everyday use, the difference is negligible.

When to use: When you need very precise control over output, such as printing a progress bar on the same line using \r (carriage return) or when you're dealing with raw bytes.

"""
import sys

sys.stdout.write("Hello, World!")
sys.stdout.write("This is on the same line.")
sys.stdout.write("\n") # Manually add a newline if you want one
sys.stdout.write("New line here.\n")
