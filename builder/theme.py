from dataclasses import dataclass
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment


@dataclass
class Theme:

    title_color: str
    section_color: str
    label_color: str
    background_color: str
    title_font_color: str


BLUE_THEME = Theme(
    title_color="1F4E78",
    section_color="D9EAF7",
    label_color="F2F2F2",
    background_color="FFFFFF",
    title_font_color="FFFFFF"
)


class ThemeManager:

    def __init__(self, theme=BLUE_THEME):

        self.theme = theme

        self.title_fill = PatternFill(
            fill_type="solid",
            fgColor=theme.title_color
        )

        self.section_fill = PatternFill(
            fill_type="solid",
            fgColor=theme.section_color
        )

        self.label_fill = PatternFill(
            fill_type="solid",
            fgColor=theme.label_color
        )

        self.title_font = Font(
            bold=True,
            size=20,
            color=theme.title_font_color
        )

        self.header_font = Font(
            bold=True,
            size=13
        )

        self.normal_font = Font(
            size=11
        )

        thin = Side(style="thin")

        self.border = Border(
            left=thin,
            right=thin,
            top=thin,
            bottom=thin
        )

        self.center = Alignment(
            horizontal="center",
            vertical="center"
        )