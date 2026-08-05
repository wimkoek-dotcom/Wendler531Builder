from builder.styles import *


class ProgressBuilder:

    def __init__(self, workbook):
        self.workbook = workbook

    def build(self):

        self.create_pr_tracker()

        self.create_progress()

        self.create_graph_data()

    # --------------------------------------------------

    def create_pr_tracker(self):

        ws = self.workbook.create_sheet("PR Tracker")

        headers = [

            "Datum",

            "Oefening",

            "Gewicht",

            "Reps",

            "Geschatte 1RM",

            "Opmerking"

        ]

        for col, text in enumerate(headers, start=1):

            c = ws.cell(row=1, column=col)

            c.value = text

            c.fill = TITLE_FILL

            c.font = TITLE_FONT

            c.alignment = CENTER

        for col in "ABCDEF":

            ws.column_dimensions[col].width = 22

    # --------------------------------------------------

    def create_progress(self):

        ws = self.workbook.create_sheet("Progressie")

        ws["A1"] = "Voortgang"

        ws["A1"].fill = TITLE_FILL

        ws["A1"].font = TITLE_FONT

        ws.merge_cells("A1:F2")

        headers = [

            "Datum",

            "Squat TM",

            "Bench TM",

            "Deadlift TM",

            "OHP TM",

            "Volume"

        ]

        row = 4

        for col, text in enumerate(headers, start=1):

            c = ws.cell(row=row, column=col)

            c.value = text

            c.fill = SECTION_FILL

            c.font = HEADER_FONT

        for col in "ABCDEF":

            ws.column_dimensions[col].width = 20

    # --------------------------------------------------

    def create_graph_data(self):

        ws = self.workbook.create_sheet("GrafiekData")

        ws["A1"] = "Deze sheet wordt automatisch gebruikt voor grafieken."

        ws.sheet_state = "hidden"