from bs4 import BeautifulSoup
import requests
from spellchecker import SpellChecker
import csv
from urllib.parse import urljoin
import re

def extract_urls(main_url): 
    urls = requests.get(main_url)
    soup = BeautifulSoup(urls.text, "html.parser")
    
    links = [urljoin(main_url, a['href']) for a in soup.find_all('a', href=True)]
    links_list = []
    for l in links:
        links_list.append(l)
    return links_list

def extract_text(url: str):
    page = requests.get(url)
    soup = BeautifulSoup(page.text, 'html')

    for script in soup(["script", "style"]):
        script.extract()  
    text = soup.get_text(separator=' ')
    text = " ".join(text.split())  
    final = re.sub(r'[^A-Za-z0-9\s]', '', text)  
    return final

def spell(text):
    spell = SpellChecker()
    words = text.split()
    misspelled = spell.unknown(words)
    return list(misspelled)

def program(parent_url): 
    with open("spelling_report.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["URL", " Misspelled Word"])

        site_urls = extract_urls(parent_url)
        for url in range(len(site_urls)):
            page_text = extract_text(site_urls[url])
            misspelled = spell(page_text)
           
            for word in misspelled:
                writer.writerow([site_urls[url], " " + word])

if __name__ == "__main__":
    program('https://www.example.com') # ensure this url is the sites parent url
    