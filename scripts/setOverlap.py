import logging
import os
import sys
from pathlib import Path
from PIL import Image, UnidentifiedImageError

# BORRAR EN CUANTO ACABES
#TEST_IMAGE = ("/home/krynn/Desktop/chico1.png")
TEST_IMAGE = "/home/krynn/Public/BCSS/rgbs_colorNormalized/TCGA-A2-A0CM-DX1_xmin18562_ymin56852_MPP-0.2500.png"


# Project Locations (only touch if modifying the project)
FOLDER_ROOT = Path(__file__).parents[1]
LOGGER_LOCATION = FOLDER_ROOT / "logs" / "Overlap.log"

# Creation of the logger
logging.basicConfig(filename=LOGGER_LOCATION,
                    level=logging.INFO,
                    format='%(asctime)s - %(levelname)s - %(message)s',
                    filemode='a')
logger = logging.getLogger(__name__)
logger.info("\n\n")  # Creates a bit of space between executions
logger.info("Starting Script")

# Location of the images (Change this for your own computer)
MASK_INPUT_DIR = "/home/krynn/Public/BCSS/masks"
MASK_OUTPUT_DIR = "/home/krynn/Public/BCSS/ExtendedMasks"
IMAGE_INPUT_DIR = "/home/krynn/Public/BCSS/rgbs_colorNormalized"
IMAGE_OUTPUT_DIR = "/home/krynn/Public/BCSS/ExtendedImages"

# Magic Numbers
MIRROR_SIZE = 192 #Number necessary to add overlap of 25% to 256x256 window. Could be wrong so it might change.

mask_in = ""
mask_out = ""
image_in = ""
image_out = ""


def main():
    if not check_directories():
        logger.critical("One of the output directories does not exist.")
        sys.exit("One of the output directories does not exist. Check Overlap.log to find which ones.")


# Used to check if the I/O directories exists. Returns False if any location is invalid, and True in EOC. Also writes in the log the result of each operation.
def check_directories() -> bool:
    all_files_exist = True
    logger.info("Validating mask image input folder.")

    # Declaring global variables
    global mask_in
    global mask_out
    global image_in
    global image_out

    # Mask Input
    mask_in = Path(MASK_INPUT_DIR)
    if not mask_in.is_dir():
        all_files_exist = False
        logger.critical(f"Mask input folder does not exist: {mask_in}")
    else:
        logger.info(f"Mask input folder found: {mask_in}")

    # Mask Output
    mask_out = Path(MASK_OUTPUT_DIR)
    if not mask_out.is_dir():
        all_files_exist = False
        logger.critical(f"Mask output folder does not exist: {mask_out}")
    else:
        logger.info(f"Mask output folder found: {mask_out}")

    # Image Input
    image_in = Path(IMAGE_INPUT_DIR)
    if not image_in.is_dir():
        all_files_exist = False
        logger.critical(f"Image input folder does not exist: {image_in}")
    else:
        logger.info(f"Image input folder found: {image_in}")

    # Image Output
    image_out = Path(IMAGE_OUTPUT_DIR)
    if not image_out.is_dir():
        all_files_exist = False
        logger.critical(f"Image output folder does not exist: {image_out}")
    else:
        logger.info(f"Image output folder found: {image_out}")

    logger.info("Completed file validation.")

    return all_files_exist

# Adds the needed padding, according to the magic number MIRROR_SIZE. Returns None if the path doesn't exist or the path isn't a png, and the result image in EOC. Also raises a log input, but only in case of failure to not saturate the log.
# THIS DOESN'T SAVE THE IMAGE, IT'S NOT IT'S PURPOSE
def mirror_borders(image_path) -> Image.Image|None:

    # Checking if path exists.
    if not Path(image_path).is_file():
        logger.error(f"{image_path} does not exist.")
        return None
    #Checking if path is png
    try:
        with Image.open(image_path) as img:
            img.verify()  # checks integrity
            if img.format != "PNG":
                logger.error(f"{image_path} is not a PNG image.")
                return None
    except (UnidentifiedImageError, OSError, SyntaxError):
        logger.error(f"{image_path}'s type couldn't be recognized.")
        return None

    image = Image.open(image_path)
    w, h = image.size
    final_image = Image.new("RGB", (w + (MIRROR_SIZE * 2), h + (MIRROR_SIZE * 2)))

    # Copying the center of the image
    center = image.crop((0, 0, w, h))
    final_image.paste(center, (MIRROR_SIZE, MIRROR_SIZE))

    # Mirroring sides
    l = image.crop((0, 0, MIRROR_SIZE, h)).transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    r = image.crop((w - MIRROR_SIZE, 0, w, h)).transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    u = image.crop((0, 0, w, MIRROR_SIZE)).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
    d = image.crop((0, h - MIRROR_SIZE, w, h)).transpose(Image.Transpose.FLIP_TOP_BOTTOM)

    final_image.paste(l, (0, MIRROR_SIZE))
    final_image.paste(r, (w + MIRROR_SIZE, MIRROR_SIZE))
    final_image.paste(u, (MIRROR_SIZE, 0))
    final_image.paste(d, (MIRROR_SIZE, h + MIRROR_SIZE))

    # Mirroring corners
    ul = image.crop((0, 0, MIRROR_SIZE, MIRROR_SIZE)).transpose(Image.Transpose.FLIP_LEFT_RIGHT).transpose(
        Image.Transpose.FLIP_TOP_BOTTOM)
    ur = image.crop((w - MIRROR_SIZE, 0, w, MIRROR_SIZE)).transpose(Image.Transpose.FLIP_LEFT_RIGHT).transpose(
        Image.Transpose.FLIP_TOP_BOTTOM)
    dl = image.crop((0, h - MIRROR_SIZE, MIRROR_SIZE, h)).transpose(Image.Transpose.FLIP_LEFT_RIGHT).transpose(
        Image.Transpose.FLIP_TOP_BOTTOM)
    dr = image.crop((w - MIRROR_SIZE, h - MIRROR_SIZE, w, h)).transpose(Image.Transpose.FLIP_LEFT_RIGHT).transpose(
        Image.Transpose.FLIP_TOP_BOTTOM)

    final_image.paste(ul, (0, 0))
    final_image.paste(ur, (w + MIRROR_SIZE, 0))
    final_image.paste(dl, (0, h + MIRROR_SIZE))
    final_image.paste(dr, (w + MIRROR_SIZE, h + MIRROR_SIZE))

    return final_image


# Executes the code
if __name__ == "__main__":
    main()
