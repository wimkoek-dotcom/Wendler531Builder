from builder.config import *

# ==========================================
# Wendler 5/3/1 Calculator
# ==========================================

class WendlerCalculator:

    def __init__(self):

        self.round_to = ROUND_TO

    # --------------------------------------

    def round_weight(self, weight):

        return round(weight / self.round_to) * self.round_to

    # --------------------------------------

    def training_max(self, one_rm):

        return self.round_weight(one_rm * 0.90)

    # --------------------------------------

    def week1(self, one_rm):

        tm = self.training_max(one_rm)

        return [

            self.round_weight(tm * 0.65),

            self.round_weight(tm * 0.75),

            self.round_weight(tm * 0.85)

        ]

    # --------------------------------------

    def week2(self, one_rm):

        tm = self.training_max(one_rm)

        return [

            self.round_weight(tm * 0.70),

            self.round_weight(tm * 0.80),

            self.round_weight(tm * 0.90)

        ]

    # --------------------------------------

    def week3(self, one_rm):

        tm = self.training_max(one_rm)

        return [

            self.round_weight(tm * 0.75),

            self.round_weight(tm * 0.85),

            self.round_weight(tm * 0.95)

        ]

    # --------------------------------------

    def deload(self, one_rm):

        tm = self.training_max(one_rm)

        return [

            self.round_weight(tm * 0.40),

            self.round_weight(tm * 0.50),

            self.round_weight(tm * 0.60)

        ]

    # --------------------------------------

    def all_weeks(self, one_rm):

        return {

            "tm": self.training_max(one_rm),

            "week1": self.week1(one_rm),

            "week2": self.week2(one_rm),

            "week3": self.week3(one_rm),

            "deload": self.deload(one_rm)

        }