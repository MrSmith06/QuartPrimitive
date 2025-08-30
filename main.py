# 1.0.1

import os

import uvicorn
from dotenv import load_dotenv
from loguru import logger

from app import app

load_dotenv()


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=int(os.getenv("PORT", 5333)))
