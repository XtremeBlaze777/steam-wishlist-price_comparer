import os, sys
import requests
import bs4 as soup
from typing import Optional

KEY = f"STEAM_API_KEY"
ERR = f"[Error]"
SUCCESS = f"[Success]"

BASE_URL = "https://api.steampowered.com"
WISHLIST_API = BASE_URL + "/IWishlistService/GetWishlist/v1"


def load_env(dotenv_path: Optional[str] = None) -> str:
    errstr = f""
    if KEY not in os.environ:
        try:
            from dotenv import load_dotenv
            if not load_dotenv(dotenv_path=dotenv_path):
                errstr = f"{ERR} {KEY} not in OS env and dotenv file not located"
            elif KEY not in os.environ:
                errstr = f"{ERR} {KEY} not in OS env or provided dotfile"
        except ImportError:
            errstr = f"{ERR} {KEY} not in OS env and dotenv not installed"

    if KEY in os.environ:
        errstr = SUCCESS
    return errstr


def wishlisted_sale():
    pass


def steamdb_prices(games: dict):
    pass


if __name__ == "__main__":
    if len(sys.argv) > 1:
        load_res = load_env(sys.argv[1])
    else:
        load_res = load_env()
    
    if load_res != SUCCESS:
        print(load_res)
        exit(1)

    