from SRC.Langchain import Vector_store_builder
from SRC.recommender import AnimeRecommender
from config.config import GROQ_API_KEY, MODEL
from utils.logger import get_logger
from utils.custom_exeption import CustomException

logger = get_logger(__name__)

class AnimeRecommendationPipeline:
    def __init__(self, persist_dir="chroma_db"):
        try:
            logger.info("Initializing Recommendation Pipeline")

            vector_builder = Vector_store_builder(csv_path="", persist_dir=persist_dir)
            retriever = vector_builder.load_Vector_store().as_retriever()  # ✅ fix
            self.recommender_model = AnimeRecommender(retriever, GROQ_API_KEY, MODEL)

            logger.info("Pipeline initialized successfully...")
        
        except Exception as e:
            logger.error(f"Failed to initialize pipeline: {str(e)}")
            raise CustomException("Error during pipeline initialization", e)

    def get_recommendation(self, query: str) -> str:
        try:
            logger.info(f"Received a query: {query}")
            recommendation = self.recommender_model.get_recommendation(query)
            logger.info("Recommendation generated successfully")
            return recommendation
        except Exception as e:
            logger.error(f"Failed to generate recommendation: {str(e)}")
            raise CustomException("Error during recommendation", e)
