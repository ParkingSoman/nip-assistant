import os
import requests

GOV_INFO_KEY = os.environ.get("GOV_INFO_KEY")
EXIST_CODE = 200

def check_doc_exist(doc_link: str) -> bool:
    r = requests.get(doc_link)
    return r.status_code == EXIST_CODE # means request returned result, therefore document exists

def build_link(code: str, congress: int, branch: str, committee: str, serial: int) -> str:
    return f"https://www.govinfo.gov/link/{code}/{congress}/{branch}/{committee}/{serial}?link-type=html"

def download_links(congress_nums: list[int]):
    codes: list[str] = ["chrg"]
    branches: list[str] = ["house", "senate"]
    committees: list[str] = ["intelligence"]
    max_serial: int = 300 # NOTE: There's a better way to do this which gets in the way of developer speed (as I do excessive type hinting...)
    '''
    current problem is i guess at what exists instead of seeing what exists in the intelligence committee, which can be optimized certainly...
    '''

    f = open("langchain_docs.txt", "w")
    for congress_num in congress_nums:
        for code in codes:
            for branch in branches:
                for committee in committees:
                    for serial in range(1, max_serial+1):
                        link: str = build_link(code, congress_num, branch, committee, serial)
                        if check_doc_exist(link):
                            f.write(link + "\n")
                            print(link)
    f.close()

if __name__ == "__main__":
    download_links([113, 114, 115, 116, 117, 118])
