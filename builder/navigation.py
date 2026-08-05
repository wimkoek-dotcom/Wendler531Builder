from openpyxl.styles import Font
from builder.styles import *


class Navigation:

    def __init__(self, workbook):
        self.workbook = workbook

    def button(self, ws, cell, text, target):

        c = ws[cell]

        c.value = text
        c.font = Font(
            color="FFFFFF",
            bold=True
        )

        c.fill = TITLE_FILL

        c.alignment = CENTER

        c.hyperlink = f"#{target}!A1"

    def dashboard_buttons(self):

        if "Dashboard" not in self.workbook.sheetnames:
            return

        ws = self.workbook["Dashboard"]

        buttons = [

            ("A25","Dinsdag","Dinsdag"),
            ("A26","Donderdag","Donderdag"),
            ("A27","Zondag","Zondag"),

            ("D25","01 Back Squat","01 Back Squat"),
            ("D26","06 Bench Press","06 Bench Press"),
            ("D27","18 Bent Over Row","18 Bent Over Row"),

            ("G25","Progressie","Progressie"),
            ("G26","PR Tracker","PR Tracker"),
            ("G27","Grafieken","Grafieken")

        ]

        for cell,text,target in buttons:

            self.button(
                ws,
                cell,
                text,
                target
            )

    def exercise_buttons(self):

        sheets = self.workbook.sheetnames

        exercises = [

            s for s in sheets

            if s[:2].isdigit()

        ]

        for i,name in enumerate(exercises):

            ws = self.workbook[name]

            self.button(
                ws,
                "A50",
                "Dashboard",
                "Dashboard"
            )

            if i > 0:

                self.button(
                    ws,
                    "B50",
                    "Vorige",
                    exercises[i-1]
                )

            if i < len(exercises)-1:

                self.button(
                    ws,
                    "C50",
                    "Volgende",
                    exercises[i+1]
                )