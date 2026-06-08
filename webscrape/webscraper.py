import requests
from bs4 import BeautifulSoup

url = "https://www.hartman.org.il/the-bible-the-talmud-and-the-new-testament/?gad_source=1&gad_campaignid=23065867377&gbraid=0AAAAADp726Ocke8vodcy6bWrnJcT34oiR&gclid=Cj0KCQjwrZTRBhDSARIsAHidYfefac7t3l9xTr1A-ePzEyfwGArux0gHYyk7YqRAZtyCWzQP_iYs8vQaAlR4EALw_wcB"

response = requests.get(url)
soup = BeautifulSoup(response.content, "html.parser")

#Extract Data
if response.status_code == 200:
    paragraphs = soup.find_all("p")

    print(str(response.status_code))
    for paragraph in paragraphs:
        print(paragraph.text.strip())
else:
    print(f"Failed to retrieve the web page: Error {response.status_code}")