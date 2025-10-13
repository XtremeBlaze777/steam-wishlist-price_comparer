import os, sys
import requests
import json
import bs4 as soup
from typing import Optional


ERR = f"[Error]"
SUCCESS = f"[Success]"

BASE_URL = "https://api.steampowered.com"
API_WISHLIST = BASE_URL + "/IWishlistService/GetWishlist/v1"
API_APPNEWS = BASE_URL + "/ISteamUserStats/GetSchemaForGame/v2"

KEY_FORMAT = "format"
KEY_STEAMID64 = "steamid"
KEY_APPID = "appid"
KEY_STEAM_API_KEY = "key"

VALUE_FORMAT = "json"

ENV_STEAMID64 = "STEAMID64"
ENV_STEAM_API_KEY = "STEAM_API_KEY"


# customizable
KEY_STEAMID = KEY_STEAMID64
ENV_STEAMID = ENV_STEAMID64


def printer(obj):
    [print(el) for el in obj]


def load_env(dotenv_path: Optional[str] = None) -> str:
    errstr = f""
    if ENV_STEAM_API_KEY not in os.environ:
        try:
            from dotenv import load_dotenv
            if not load_dotenv(dotenv_path=dotenv_path):
                errstr = f"{ERR} {ENV_STEAM_API_KEY} not in OS env and dotenv file not located"
            elif ENV_STEAM_API_KEY not in os.environ:
                errstr = f"{ERR} {ENV_STEAM_API_KEY} not in OS env or provided dotfile"
        except ImportError:
            errstr = f"{ERR} {ENV_STEAM_API_KEY} not in OS env and dotenv not installed"

    if ENV_STEAM_API_KEY in os.environ:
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

    payload = {
        KEY_FORMAT: VALUE_FORMAT,
        KEY_STEAMID: os.environ[ENV_STEAMID],
        KEY_STEAM_API_KEY: os.environ[ENV_STEAM_API_KEY]
    }

    r_wish = requests.get(url=API_WISHLIST, params=payload)
    r_wish.raise_for_status()
    if r_wish.status_code != requests.codes.ok:
        # theoretically should be caught by above line
        print(f"{ERR} Received status code {r_wish.status_code}")
        exit(1)

    j_wish = json.loads(r_wish.text)
    wishlist: dict = j_wish['response']['items']

    for app_data in wishlist:
        payload[KEY_APPID] = app_data[KEY_APPID]
        r_appnews = requests.get(url=API_APPNEWS, params=payload)
        j_appnews = json.loads(r_appnews.text)
        print(j_appnews)
        
        # print(j_appnews['game']['gameName'])
        # counter = 0
        # for attribute in j_appnews['game']:
        #     if counter >= 2:
        #         break
        #     print(j_appnews['game'][attribute])
        #     counter += 1
        # attributes = j_appnews['game']
        # for stats in j_appnews['game']['availableGameStats']['stats']:
        #     print(stats)


        break
