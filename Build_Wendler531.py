import os

from openpyxl import Workbook

from builder.workbook import WorkbookBuilder


print("=" * 50)
print("PREMIUM WENDLER 5/3/1 BUILDER")
print("=" * 50)

os.makedirs("output", exist_ok=True)

wb = Workbook()

builder = WorkbookBuilder(wb)
builder.build()

bestand = os.path.join(
    "output",
    "Wendler531_Master.xlsx"
)

wb.save(bestand)

print()
print("Excel opgeslagen:")
print(bestand)

input("\nDruk op Enter...")