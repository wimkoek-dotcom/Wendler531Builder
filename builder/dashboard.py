from openpyxl.styles import Font
from builder.styles import *

def build_dashboard(wb):

    ws = wb.active
    ws.title = "Dashboard"

    # -------------------------
    # Kolombreedtes
    # -------------------------

    widths = {
        "A":22,
        "B":18,
        "C":18,
        "D":18,
        "E":18,
        "F":18,
        "G":18,
        "H":18
    }

    for col,width in widths.items():
        ws.column_dimensions[col].width = width

    # -------------------------
    # Titel
    # -------------------------

    ws.merge_cells("A1:H2")

    c = ws["A1"]

    c.value = "PREMIUM WENDLER 5/3/1"

    c.font = TITLE_FONT

    c.fill = TITLE_FILL

    c.alignment = CENTER

    # -------------------------
    # Persoonlijke gegevens
    # -------------------------

    ws["A4"] = "Persoonlijke gegevens"
    ws["A4"].font = HEADER_FONT
    ws["A4"].fill = SECTION_FILL

    labels = [

        "Naam",

        "Leeftijd",

        "Lengte (cm)",

        "Gewicht (kg)",

        "Vetpercentage",

        "Cyclus",

        "Week"

    ]

    row = 5

    for label in labels:

        ws[f"A{row}"] = label

        ws[f"A{row}"].fill = LABEL_FILL

        ws[f"A{row}"].border = BORDER

        ws[f"B{row}"].border = BORDER

        row += 1

    # -------------------------
    # 1RM
    # -------------------------

    ws["D4"] = "1RM"

    ws["D4"].font = HEADER_FONT

    ws["D4"].fill = SECTION_FILL

    lifts = [

        "Back Squat",

        "Bench Press",

        "Deadlift",

        "Overhead Press"

    ]

    row = 5

    for lift in lifts:

        ws[f"D{row}"] = lift

        ws[f"D{row}"].fill = LABEL_FILL

        ws[f"D{row}"].border = BORDER

        ws[f"E{row}"].border = BORDER

        row += 1

    # -------------------------
    # Training Max
    # -------------------------

    ws["G4"] = "Training Max"

    ws["G4"].font = HEADER_FONT

    ws["G4"].fill = SECTION_FILL

    row = 5

    for i,lift in enumerate(lifts):

        ws[f"G{row}"] = lift

        ws[f"G{row}"].fill = LABEL_FILL

        ws[f"G{row}"].border = BORDER

        ws[f"H{row}"] = f"=ROUND(E{5+i}*0.9/2.5,0)*2.5"

        ws[f"H{row}"].border = BORDER

        row += 1

    # -------------------------
    # Navigatie
    # -------------------------

    ws["A15"] = "Navigatie"
    ws["A15"].font = HEADER_FONT
    ws["A15"].fill = SECTION_FILL

    menu = [

        "Dashboard",

        "Dinsdag",

        "Donderdag",

        "Zondag",

        "Progressie",

        "PR Tracker",

        "Grafieken"

    ]

    row = 16

    for item in menu:

        ws[f"A{row}"] = item

        ws[f"A{row}"].border = BORDER

        row += 1

    return ws

# ----------------------------------
# Week Calculator
# ----------------------------------

calc = wb.create_sheet("Week Calculator")

calc["A1"] = "Week"

calc["B1"] = "65%"

calc["C1"] = "75%"

calc["D1"] = "85%"

calc["E1"] = "70%"

calc["F1"] = "80%"

calc["G1"] = "90%"

calc["H1"] = "75%"

calc["I1"] = "85%"

calc["J1"] = "95%"

calc["K1"] = "40%"

calc["L1"] = "50%"

calc["M1"] = "60%"