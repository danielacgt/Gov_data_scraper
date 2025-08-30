from curl_cffi import AsyncSession
from config import DATA_NAME
from config import ROOT
from organization_scraper import get_all_pages_info, get_tags
from tag_scraper import tag_all_pages
from data_handle import export_data
import asyncio

#Es la funcion para procesar los tags 

async def process_tags(url:str, tag:str, organization_name:str ,session:AsyncSession):
    tag_info_pages = await tag_all_pages(url, tag, session)
    export_data(organization_name, tag, tag_info_pages)
    

async def main():
    async with AsyncSession() as session:
        organization_info = await get_all_pages_info(session)
        print(organization_info)
        for organization in organization_info:
            url = ROOT+organization["link"]
            print(f"PRUEBA ENLACE: {url}")
            lista_tags = await get_tags(url, session)
            tasks = [process_tags(url, tags, organization["title"], session) for tags in lista_tags]
            await asyncio.gather(*tasks)
            
            


if __name__ == "__main__":
    asyncio.run(main())
