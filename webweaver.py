#!/usr/bin/env python3
# made by @94yh on discord

import requests
from urllib.parse import urlparse
import time 
import os
import colorama 
import cmd
import sys
import socket
from bs4 import BeautifulSoup

def website_info(url):
    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    try:
        start = time.time()

        response = requests.get(
            url,
            timeout=10,
            headers={
                "User-Agent": "Mozilla/5.0"
            }
        )

        end = time.time()

        parsed = urlparse(response.url)
        domain = parsed.netloc

        try:
            ip = socket.gethostbyname(domain)
        except:
            ip = "Could not resolve"

        soup = BeautifulSoup(response.text, "html.parser")

        title = soup.title.string if soup.title else "No title found"

        print("\n><><><> WEBSITE-INFO <><><><")
        print("Domain:", domain)
        print("IP Address:", ip)
        print("Final URL:", response.url)
        print("Status Code:", response.status_code)
        print("Page Title:", title.strip())
        print("Server:", response.headers.get("Server", "Hidden"))
        print("Content Type:", response.headers.get("Content-Type"))
        print("Content Length:", response.headers.get("Content-Length", "Unknown"))
        print("Response Time:", round(end-start, 2), "seconds")

        print("\n<><>< SECURITY-HEADERS ><><>")
        print("HSTS:", response.headers.get("Strict-Transport-Security", "Missing"))
        print("CSP:", response.headers.get("Content-Security-Policy", "Missing"))
        print("X-Frame:", response.headers.get("X-Frame-Options", "Missing"))

        print("<><><><><><><><><><><><><><>\n")

    except requests.exceptions.RequestException as e:
        print("Error: incorrect url or command")

def banner():
    import time
    import os

    banner = fr"""{colorama.Fore.GREEN}
            ⠀⠀⠀⡠⠀⡌⠀⠀⠀⠀⠀⠀⠀⠀⢡⠀⢄⠀⠀⠀
            ⠀⠀⣰⠃⣸⠁⠀⠀⠀⠀⠀⠀⠀⠀⠈⣇⠘⣆⠀⠀
            ⠀⢀⡏⢠⡿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢻⡄⢹⡀⠀
            ⠀⣸⡇⠘⠷⢖⣒⡲⣤⣤⣤⣤⢖⣒⡲⠾⠃⢸⣇⠀
            ⠀⠻⠷⠚⠋⣩⡭⢭⣿⣿⣿⣿⡭⢭⣍⠙⠓⠾⠟⠀
            ⠀⠀⢀⣠⠞⢉⣴⠏⣽⣿⣿⣯⠹⣦⡍⠳⣄⡀⠀⠀
            ⣤⡴⠋⠁⠀⢸⣿⠀⢸⣿⣿⡏⠀⣿⡇⠀⠈⠙⢶⣤
            ⢹⡇⠀⠀⠀⢸⣿⠀⠈⣿⣿⠁⠀⣿⡇⠀⠀⠀⢸⡟
            ⠸⡇⠀⠀⠀⠀⣿⠀⠀⠘⠃⠀⠀⣿⠁⠀⠀⠀⢸⡇
⠀            ⢷⠀⠀⠀⠀⣿⠀⠀⠀⠀⠀⠀⣿⠀⠀⠀⠀⡾⠀
            ⠀⠘⡄⠀⠀⠀⢸⠀⠀⠀⠀⠀⠀⡇⠀⠀⠀⢠⠃⠀
            ⠀⠀⠐⠀⠀⠀⠈⠇⠀⠀⠀⠀⢸⠁⠀⠀⠀⠂⠀⠀
            ⠀⠀⠀⠀⠀⠀⠀⠘⠄⠀⠀⠠⠃⠀⠀⠀⠀⠀⠀⠀
     __      _____ ___   __      _____   ___   _____ ___ 
     \ \    / / __| _ )__\ \    / / __| /_\ \ / / __| _ \
      \ \/\/ /| _|| _ \___\ \/\/ /| _| / _ \ V /| _||   /
       \_/\_/ |___|___/    \_/\_/ |___/_/ \_\_/ |___|_|_\ V1.0
            MADE BY: @proudtobegreek8 ON TIKTOK
                     @94yh ON DISCORD
                      @COPYRIGHTED"""
    print(banner)

def prompt():
    while True:

        text = f"""{colorama.Fore.GREEN}
┌──(Web㉿Weaver)-[~]
└─$ """
        cmd = input(text)
        
        if cmd == "exit":
            os._exit(0)
        elif cmd == "help":
            print("type in a website url (example.com)")
            print("to get info on it")
            print("type (exit) to exit the tool")

            return prompt()

        website_info(cmd)
        
        return input(text)

banner()
        

while True:
    cmd = prompt()



                                                     