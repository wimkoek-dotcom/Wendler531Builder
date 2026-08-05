from openpyxl.styles import (
    Font,
    PatternFill,
    Border,
    Side,
    Alignment
)

# -------------------------------------------------
# Kleuren
# -------------------------------------------------

DARK_BLUE = "1F4E78"
LIGHT_BLUE = "D9EAF7"
LIGHT_GREY = "F2F2F2"
WHITE = "FFFFFF"

# -------------------------------------------------
# Fonts
# -------------------------------------------------

TITLE_FONT = Font(
    color=WHITE,
    bold=True,
    size=20
)

HEADER_FONT = Font(
    bold=True,
    size=14
)

NORMAL_FONT = Font(
    size=11
)

# -------------------------------------------------
# Fills
# -------------------------------------------------

TITLE_FILL = PatternFill(
    fill_type="solid",
    fgColor=DARK_BLUE
)

SECTION_FILL = PatternFill(
    fill_type="solid",
    fgColor=LIGHT_BLUE
)

LABEL_FILL = PatternFill(
    fill_type="solid",
    fgColor=LIGHT_GREY
)

# -------------------------------------------------
# Borders
# -------------------------------------------------

THIN = Side(style="thin")

BORDER = Border(
    left=THIN,
    right=THIN,
    top=THIN,
    bottom=THIN
)

# -------------------------------------------------
# Alignments
# -------------------------------------------------

CENTER = Alignment(
    horizontal="center",
    vertical="center"
)

LEFT = Alignment(
    horizontal="left",
    vertical="center"
)