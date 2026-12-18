import shutil

width, height = shutil.get_terminal_size()
print(f"{width} columns × {height} rows.")
if width < 100 or height < 30:
    print("Required frame: 100 columns × 30 rows. Resize and run again.")
else:
    print("Ready to draw.")
