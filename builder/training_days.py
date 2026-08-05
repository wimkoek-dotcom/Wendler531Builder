from openpyxl.styles import Font
from builder.styles import *


def create_training_sheet(wb, title, main_lift, assistance):

    ws = wb.create_sheet(title)

    # -----------------------
    # Kolombreedtes
    # -----------------------

    widths = {
        "A":28,
        "B":12,
        "C":12,
        "D":12,
        "E":12,
        "F":12
    }

    for col,width in widths.items():
        ws.column_dimensions[col].width = width

    # -----------------------
    # Titel
    # -----------------------

    ws.merge_cells("A1:F2")

    c = ws["A1"]

    c.value = title

    c.fill = TITLE_FILL
    c.font = TITLE_FONT
    c.alignment = CENTER

    # -----------------------
    # Hoofdlift
    # -----------------------

    ws["A4"] = "Hoofdlift"
    ws["A4"].fill = SECTION_FILL
    ws["A4"].font = HEADER_FONT

    ws["A5"] = main_lift

    headers = [
        "%",
        "Gewicht",
        "Reps",
        "RPE",
        "Voltooid"
    ]

    columns = ["B","C","D","E","F"]

    for col,h in zip(columns,headers):

        ws[f"{col}5"] = h

        ws[f"{col}5"].fill = LABEL_FILL

        ws[f"{col}5"].border = BORDER

    percentages = [

        "65%",

        "75%",

        "85%"

    ]

    row = 6

    for p in percentages:

        ws[f"B{row}"] = p

        for col in columns:

            ws[f"{col}{row}"].border = BORDER

        row += 1

    # -----------------------
    # Accessoires
    # -----------------------

    ws["A11"] = "Accessoire oefeningen"

    ws["A11"].fill = SECTION_FILL

    ws["A11"].font = HEADER_FONT

    row = 12

    for exercise in assistance:

        ws[f"A{row}"] = exercise

        for col in columns:

            ws[f"{col}{row}"].border = BORDER

        ws[f"A{row}"].border = BORDER

        row += 1


def build_training_days(wb):

    create_training_sheet(

        wb,

        "Dinsdag",

        "Back Squat",

        [

            "Romanian Deadlift",

            "Bulgarian Split Squat",

            "Hanging Leg Raise",

            "Standing Calf Raise"

        ]

    )

    create_training_sheet(

        wb,

        "Donderdag",

        "Bench Press",

        [

            "Incline Dumbbell Press",

            "Chest Supported Row",

            "Dumbbell Shoulder Press",

            "Face Pull",

            "Lateral Raise"

        ]

    )

    create_training_sheet(

        wb,

        "Zondag",

        "Deadlift",

        [

            "Shoulder Press",

            "Seated Row",

            "Chest Press",

            "Cable Lateral Raise",

            "Cable Face Pull",

            "Bent Over Row"

        ]

    )