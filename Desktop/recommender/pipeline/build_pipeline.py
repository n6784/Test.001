import sys
import os

# add project root to Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from SRC.Langchain import Vector_store_builder
from SRC.Data_loader import animedataloader
from dotenv import load_dotenv
from utils.logger import get_logger
from utils.custom_exeption import CustomException

load_dotenv()
logger = get_logger(__name__)

def main():
    try:
        logger.info("Starting to build pipeline")

        csv_path = r"C:\Users\Zaidz\Desktop\recommender\Data\anime.csv"
        loader = animedataloader(csv_path, csv_path)
        processed_csv = loader.load_and_process()

        logger.info("Data loaded and processed")

        vector_builder = Vector_store_builder(processed_csv)
        vector_builder.build_and_save_vectorstore()

        logger.info("Vector store built successfully")
        logger.info("Pipeline built successfully")
        
    except Exception as e:
        logger.error(f"Failed to execute pipeline: {str(e)}")
        raise CustomException("Error during pipeline", e)

if __name__ == "__main__":
    main()

