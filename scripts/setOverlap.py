import logging
import os
from pathlib import Path
import config

print("Script:", __file__)
print("Config:", config.__file__)
print("Value:", repr(config.IMAGE_INPUT_DIR))
print("Env:", repr(os.environ.get("IMAGE_INPUT_DIR")))

#Project Locations (only touch if modifying the project)
FOLDER_ROOT = Path(__file__).parents[1]
LOGGER_LOCATION = FOLDER_ROOT / "logs" / "Overlap.log"

#Creation of the logger
logging.basicConfig(filename= LOGGER_LOCATION,
                    level=logging.INFO,
                    format='%(asctime)s - %(levelname)s - %(message)s',
                    filemode='a')
logger = logging.getLogger(__name__)
logger.info("\n\n") #Creates a bit of space between executions
logger.info("Starting Script")

#Location of the images (Change this for your own computer)
IMAGE_INPUT_DIR = "/home/krynn/Public/BCSS/rgbs_colorNormalized"
MASK_INPUT_DIR = "/home/krynn/Public/BCSS/Masks"
IMAGE_OUTPUT_DIR = "/home/krynn/Public/BCSS/ExtendedImages"
MASK_OUTPUT_DIR = "home/krynn/Public/BCSS/ExtendedMasks"

mask_in = ""
mask_out = ""
image_in = ""
image_out = ""



def main():
    print(check_directories())

#Used to check if the I/O directories exists. Returns False if any location is invalid, and True in EOC. Also writes in the log the result of each operation.
def check_directories() -> bool:
    all_files_exist = True
    logger.info("Validating mask image input folder.")

    #Mask Input
    mask_in = Path(IMAGE_INPUT_DIR)
    if not mask_in.is_dir():
        all_files_exist = False
        logger.critical(f"Mask input folder does not exist: {mask_in}")
    else:
        logger.info(f"Mask input folder found: {mask_in}")

    #Mask Output
    mask_out = Path(IMAGE_OUTPUT_DIR)
    if not mask_out.is_dir():
        all_files_exist = False
        logger.critical(f"Mask output folder does not exist: {mask_out}")
    else:
        logger.info(f"Mask output folder found: {mask_out}")

    #Image Input
    image_in = Path(IMAGE_INPUT_DIR)
    if not image_in.is_dir():
        all_files_exist = False
        logger.critical(f"Image input folder does not exist: {image_in}")
    else:
        logger.info(f"Image input folder found: {image_in}")

    #Image Output
    image_out = Path(IMAGE_OUTPUT_DIR)
    if not image_out.is_dir():
        all_files_exist = False
        logger.critical(f"Image output folder does not exist: {image_out}")
    else:
        logger.info(f"Image output folder found: {image_out}")

    logger.info("Completed file validation.")

    return all_files_exist


#Executes the code
if __name__ == "__main__":
    main()