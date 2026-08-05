from builder.images import ImageManager
import os

from openpyxl.drawing.image import Image

from builder.styles import *

EXERCISES = [

("01 Back Squat","01.png"),
("02 Romanian Deadlift","02.png"),
("03 Bulgarian Split Squat","03.png"),
("04 Hanging Leg Raise","04.png"),
("05 Standing Calf Raise","05.png"),
("06 Bench Press","06.png"),
("07 Incline Dumbbell Press","07.png"),
("08 Chest Supported Row","08.png"),
("09 Dumbbell Shoulder Press","09.png"),
("10 Face Pull","10.png"),
("11 Lateral Raise","11.png"),
("12 Rear Delt Fly","12.png"),
("13 Seated Row","13.png"),
("14 Chest Press","14.png"),
("15 Shoulder Press","15.png"),
("16 Cable Lateral Raise","16.png"),
("17 Cable Face Pull","17.png"),
("18 Bent Over Row","18.png")

]


def build_exercises(wb):

    
    for exercise,image_name in EXERCISES:

        ws = wb.create_sheet(exercise)

        ws.column_dimensions["A"].width = 30
        ws.column_dimensions["B"].width = 25
        ws.column_dimensions["C"].width = 25
        ws.column_dimensions["D"].width = 25

        ws.merge_cells("A1:D2")

        c = ws["A1"]

        c.value = exercise

        c.fill = TITLE_FILL
        c.font = TITLE_FONT
        c.alignment = CENTER

manager = ImageManager()

manager.add_image(
    ws,
    image_name,
    "A4",
    600,
    340
)

        ws["A24"] = "Techniek"
        ws["A24"].font = HEADER_FONT
        ws["A24"].fill = SECTION_FILL

        ws["A25"] = ""

        ws["A31"] = "Belangrijkste spiergroepen"
        ws["A31"].font = HEADER_FONT
        ws["A31"].fill = SECTION_FILL

        ws["A38"] = "Mijn notities"
        ws["A38"].font = HEADER_FONT
        ws["A38"].fill = SECTION_FILL

        for r in range(39,50):

            ws[f"A{r}"].border = BORDER
            ws[f"B{r}"].border = BORDER
            ws[f"C{r}"].border = BORDER
            ws[f"D{r}"].border = BORDER