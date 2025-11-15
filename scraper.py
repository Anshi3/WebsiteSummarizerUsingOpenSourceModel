# BeautifulSoup ek magic channi jaisi hoti hai jo website ka text nikaalti hai
from bs4 import BeautifulSoup

# requests ek postman jaisa hota hai jo website se data le aata hai
import requests


# Yeh header browser ki acting karta hai taaki website data de de
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36"
}


def fetch_website_contents(url):
    """
    Yeh function website ka title aur text laata hai.
    Aur last me text ko 2,000 characters tak kaat deta hai (bahut lamba na ho).
    """

    # Website ko call kar rahe hai aur uska data le rahe hain
    response = requests.get(url, headers=headers)

    # BeautifulSoup data ko safai karke readable banata hai
    soup = BeautifulSoup(response.content, "html.parser")

    # Agar website ka title hai to le lo, warna bol do "No title found"
    title = soup.title.string if soup.title else "No title found"

    # Agar website me body (main text area) hai to:
    if soup.body:
        # Yeh script, style, image jaise extra cheezein hata deta hai (kyunki text me kaam ki nahi)
        for irrelevant in soup.body(["script", "style", "img", "input"]):
            irrelevant.decompose()

        # Ab body ka saara text safai karke nikal lo
        text = soup.body.get_text(separator="\n", strip=True)
    else:
        # Agar body hi nahi hai to text khaali rakho
        text = ""

    # Title + text ko jod kar sirf 2,000 characters tak return kar rahe hain
    return (title + "\n\n" + text)[:2_000]



def fetch_website_links(url):
    """
    Yeh function website ke saare links nikaalta hai.
    (Haan thoda slow hai kyunki upar jaisa parsing do baar ho raha hai,
    but code simple rakhne ke liye aise likha hai.)
    """

    # Website ko fir se call kar rahe hain
    response = requests.get(url, headers=headers)

    # Soup fir se banaya taaki links dhoond sake
    soup = BeautifulSoup(response.content, "html.parser")

    # Saare <a> tags se href (link) nikaal liye
    links = [link.get("href") for link in soup.find_all("a")]

    # Sirf woh links return karo jo empty nahi hain
    return [link for link in links if link]
