from builder.dashboard import build_dashboard
from builder.training_days import build_training_days
from builder.exercise_pages import build_exercises
from builder.navigation import Navigation
from builder.progress import ProgressBuilder


class WorkbookBuilder:

    def __init__(self, workbook):
        self.workbook = workbook

    def build(self):

        print("=" * 50)
        print("Workbook opbouwen...")
        print("=" * 50)

        # Dashboard
        print("1/6 Dashboard...")
        build_dashboard(self.workbook)

        # Trainingsdagen
        print("2/6 Trainingsdagen...")
        build_training_days(self.workbook)

        # Oefeningen
        print("3/6 Oefenpagina's...")
        build_exercises(self.workbook)

        # Navigatie
        print("4/6 Navigatie...")
        nav = Navigation(self.workbook)
        nav.dashboard_buttons()
        nav.exercise_buttons()

        # Progressie
        print("5/6 Progressie...")
        ProgressBuilder(self.workbook).build()

        # Klaar
        print("6/6 Gereed.")