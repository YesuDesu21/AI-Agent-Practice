import os
from dotenv import load_dotenv

load_dotenv()

class AgentAPI:
    API = os.getenv('API_KEY')

class Main:
    def __init__(self):
        self.api = AgentAPI()

    

if __name__ == "__main__":
    Main()