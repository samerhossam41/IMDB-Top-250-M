import requests
from bs4 import BeautifulSoup
import csv
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import math
import os


driver = webdriver.Chrome()
driver.get("https://www.imdb.com/chart/top/")
time.sleep(3)  
soup = BeautifulSoup(driver.page_source, "lxml")

movie_detalis=[]
def main(soup):
    movies=soup.select("li.ipc-metadata-list-summary-item") #250 moive
    def movie_info(movie):
        #OR # movie_id=movie.find("div",class_="ipc-signpost__text").text.strip()
        movie_id=movie.select_one("div.ipc-signpost__text").text.strip("#")
        movie_name=movie.find("h3",class_="ipc-title__text").text.strip()
        Year=int(movie.find_all("span",class_="cli-title-metadata-item")[0].text.strip())
        Time=movie.find_all("span",class_="cli-title-metadata-item")[1].text.strip()
        hours = 0
        minutes = 0
        parts = Time.split()
        # parts = ["2h", "22m"]
        for part in parts:
            if "h" in part:
                hours = int(part.replace("h", ""))
            elif "m" in part:
                minutes = int(part.replace("m", ""))
        total_minutes = hours * 60 + minutes
        Rate=movie.find("span",class_="ipc-rating-star--rating").text.strip()
        Vc=movie.find("span",class_="ipc-rating-star--voteCount").text.strip().strip("()")
        VoteCount = float(Vc[:-1])*1000 if Vc[-1]=="K" else float(Vc[:-1])*1000000
        Decated= str(math.floor(Year/10)*10)+"s"
        # d2=Year//10
        # print(movie_id, movie_name , Year,total_minutes ,Rate ,VoteCount, Decated)
        movie_detalis.append({
        "movie_id":movie_id,
        "movie_name":movie_name,
        "Year":Year,
        "total_minutes":total_minutes,
        "Rate":Rate,
        "VoteCount":VoteCount,
        "Decated":Decated 
    })

    for i in range(len(movies)):
        movie_info(movies[i])

main(soup)
driver.quit()

keys = movie_detalis[0].keys()
print(keys)
# folder_path = r'C:\Users\Samer\Desktop\web_scraping'
# output_file = os.path.join(folder_path, 'Top 250 M.csv')

# with open(output_file,'w', newline='', encoding='utf-8-sig') as output_file:
# # with open(r'C:\Users\Samer\Desktop\web_scraping\m.csv','w', newline='', encoding='utf-8-sig') as output_file:
#     dict_writer=csv.DictWriter(output_file,keys)
#     dict_writer.writeheader()
#     dict_writer.writerows(movie_detalis)
#     print("file created")

