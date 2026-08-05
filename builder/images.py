import os
from openpyxl.drawing.image import Image


class ImageManager:

    def __init__(self, image_folder="assets/images"):
        self.image_folder = image_folder

    def image_exists(self, filename):
        return os.path.isfile(
            os.path.join(self.image_folder, filename)
        )

    def load_image(
        self,
        filename,
        width=600,
        height=340
    ):

        path = os.path.join(
            self.image_folder,
            filename
        )

        if not os.path.exists(path):
            return None

        img = Image(path)

        img.width = width
        img.height = height

        return img

    def add_image(
        self,
        worksheet,
        filename,
        cell="A4",
        width=600,
        height=340
    ):

        img = self.load_image(
            filename,
            width,
            height
        )

        if img is None:

            worksheet[cell] = (
                "AFBEELDING NIET GEVONDEN\n\n"
                + filename
            )

            return False

        worksheet.add_image(
            img,
            cell
        )

        return True