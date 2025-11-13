from dotenv import load_dotenv
import os
import logging

load_dotenv()

"""
Urls for request
"""
URL_ARTICLE = os.environ.get("URL_ARTICLE")


"""
Database info
"""
DB_NAME = os.environ.get("DB_NAME")

logging.basicConfig(
    filename="logs/logs.log",
    level=logging.INFO,
    style="{",
    format="{asctime} [{levelname:8}] {message} | {funcName}():{lineno} | {pathname}",
    datefmt="%d.%m.%Y %H:%M:%S"
)

