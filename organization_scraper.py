from curl_cffi import AsyncSession
from bs4 import BeautifulSoup

ROOT = "https://catalog.data.gov"
HOME_LINK = f"{ROOT}/organization/"


async def get_fichas_info(url:str, session:AsyncSession):
    response_gov_data = await session.get(url)
    soup = BeautifulSoup(response_gov_data.text, "html.parser")
    fichas = soup.select("li.media-item")
    fichas_count = len(fichas)
    lista_info_fichas = []
    for ficha in fichas:
        dict_info_fichas = {}
        datasets = ficha.select_one("strong.count")
        if datasets:
            fix_datasets = int(datasets.text.split(" ")[0])
            if fix_datasets <= 50:
                dict_info_fichas["title"] = ficha.select_one("a.media-view")["title"].replace("View", "")
                dict_info_fichas["link"] = ficha.select_one("a.media-view")["href"]
                lista_info_fichas.append(dict_info_fichas)
                
    return {"amount":fichas_count, "lista_fichas":lista_info_fichas}

async def get_all_pages_info(session:AsyncSession):
    list_info_pages = []
    num = 1
    while True:
        
        link_pages = f"{HOME_LINK}?q=&sort=&page={num}"
        print(f"Starting scraper for {link_pages}")
        info_pages = await get_fichas_info(link_pages, session)
        amount_fichas = info_pages["amount"]
        if amount_fichas == 0:
            break
        
        list_info_pages.extend(info_pages["lista_fichas"])
        num += 1
        print(f"ending scraper {link_pages}")
    return list_info_pages

async def get_tags(url:str, session:AsyncSession):
    tag_list = []
    response_page = await session.get(url)
    soup = BeautifulSoup(response_page.text, "html.parser")
    ficha_tags = soup.select("nav[aria-label='Tags'] li.nav-item")
    for tag in ficha_tags:
        tag_title = tag.select_one("a span.item-label").text.replace("\n","")
        tag_list.append(tag_title)
    return tag_list

