from dotenv import load_dotenv

import os

env = load_dotenv()

value = os.getenv(key = "TEST_KEY")
print(env)
print(value is not None)