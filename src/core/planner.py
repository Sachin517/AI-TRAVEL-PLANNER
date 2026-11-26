from langchain_core.messages import HumanMessage, AIMessage
from src.chains.itenary_chain import generate_itenery
from src.utils.logger import get_logger
from src.utils.custom_exception import CustomException

logger = get_logger(__name__)


class TravelPlanner:
    def __init__(self):
        self.messages=[]
        self.city=""
        self.interest=[] 
        self.itenary=""

        logger.info("Initialised TravelPlanner instance")

    def set_city(self,city:str):
        try:
            self.city =city 
            self.messages.append(HumanMessage(content=city))
            logger.info("city set successfully")
        except Exception as e:
            logger.error(f"Error while setting the city : {e}")
            raise CustomException("Failed to set the city", e)

    def set_interest(self, interest_str: str):
        try:
            self.interests = [i.strip() for i in interest_str.split(",")]
            self.messages.append(HumanMessage(content=interest_str))
            logger.info("interest also set successfully")
        except Exception as e:
            logger.error(f"Error while setting the interest : {e}")
            raise CustomException("Failed to set the interest", e) from e

    def create_itenery(self):
         try:
              logger.info(f"generating the itenary for {self.city} and for interests : {self.interests}")
              itenary = generate_itenery(self.city, self.interests)
              self.itenary = itenary
              self.messages.append(AIMessage(content=itenary))
              logger.info("Itenary created successfully")
              return itenary
         except Exception as e:
                         logger.error(f"Error while setting the itenary : {e}")
                         raise CustomException("Failed to set the itenary", e)