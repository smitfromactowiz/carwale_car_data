import json
from lxml import html
from request_pagedata import getPageData
from concurrent.futures import ThreadPoolExecutor
from db import fetch_all_cars
from urllib.parse import urljoin

BaseUrl = "https://www.carwale.com"


# fullVariantslist = []
def process(link):
    data = getPageData(link)
    if data.status_code == 200:
        root = html.fromstring(data.text)
        alist = root.xpath('//div[contains(@class,"Kl1AE_")]//a')
        if alist:
              newlist = [{eachlist.xpath("./text()")[0]:urljoin(BaseUrl,eachlist.xpath("./@href")[0]) for eachlist in alist}]
              print(newlist)
              
            #   fullVariantslist.append({
            #        link.get("carname") : newlist
            #   })
        
              return newlist

# result = fetch_all_cars()
# with ThreadPoolExecutor(max_workers=7) as e:
#     e.map(process,result)
    
# with open("fullVariantsLinks.json","w",encoding="utf-8") as f:
#     json.dump(fullVariantslist,f)

