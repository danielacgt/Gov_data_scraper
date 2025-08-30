from curl_cffi import AsyncSession
from bs4 import BeautifulSoup

ROOT = "https://catalog.data.gov"
HOME_LINK = f"{ROOT}/organization/"

async def tag_information(url:str, params:dict, session:AsyncSession)-> list:
    response = await session.get(url,params=params)
    soup = BeautifulSoup(response.text,"html.parser")
    info_organization = soup.select("li.dataset-item.has-organization")
    list_info_organization = []
    
    for ficha in info_organization:
        dict_info_organization = {}
        dict_info_organization["titulo"] = ficha.select_one("h3 a").text
        dict_info_organization["description"] = ficha.select_one("div.notes").text.replace("\n","")
        list_html = ficha.select("li a[data-format='html']")
        dict_info_organization["html"] = [html["href"] for html in list_html if html]
        list_csv = ficha.select("li a[data-format='csv']")
        dict_info_organization["csv"] = [csv["href"] for csv in list_csv if csv]
        list_pdf = ficha.select("li a[data-format='pdf']")
        dict_info_organization["pdf"] = [pdf["href"] for pdf in list_pdf if pdf]
        list_json = ficha.select("li a[data-format='geojson']")
        dict_info_organization["json"] = [json["href"] for json in list_json if json]
        list_xml = ficha.select("li a[data-format='xml']")
        dict_info_organization["xml"] = [xml["href"] for xml in list_xml if xml]
        
        list_info_organization.append(dict_info_organization)
    return list_info_organization


async def tag_all_pages(url:str, tag_name:str ,session:AsyncSession):

    list_info_pages = []

    num = 1
    while True:
        params = {
            "tags":tag_name,
            "page": num,
        }
        
        print(f"Starting scraper for {url} tag name: {tag_name} num page: {num}")
        info_tags = await tag_information(url, params ,session)
        if len(info_tags) == 0:
            break
        
        list_info_pages.extend(info_tags)
        num += 1
    return list_info_pages

if __name__ == "__main__":
    url_pag = "https://catalog.data.gov/organization/city-of-chesapeake?tags=boundaries"
    name_tag = "__"
    name_organization = "city-of-chesapeake"


#print(get_all_pages_info()) 

#information = tag_all_pages(f"https://catalog.data.gov/organization/{name_organization}", name_tag ,session)
#print(get_all_pages_info())

#export_data(name_organization, name_tag, information)