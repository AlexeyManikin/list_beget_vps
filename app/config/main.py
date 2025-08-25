__author__ = 'Alexey Manikin'

import os
from datetime import datetime
import getpass
from dotenv import load_dotenv

load_dotenv()

CURRENT_PATH = os.path.dirname(os.path.dirname(os.path.abspath(__file__)) + '/../')

LOGIN = None or os.environ.get("BEGET_LOGIN") or input("Beget login: ").strip()
PASSWORD = None or os.environ.get("BEGET_PASSWORD") or getpass.getpass("Beget password: ")