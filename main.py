
from dotenv import dotenv_values, load_dotenv
load_dotenv()

print(dotenv_values(".env").get("API_KEY"))

print ("hello world")
