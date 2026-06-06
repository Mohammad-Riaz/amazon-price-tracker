from bs4 import BeautifulSoup
import requests
import os
from dotenv import load_dotenv
import smtplib
import lxml

# ====================== Initializing Variables ===========================
load_dotenv()

# Practice
# url = "https://appbrewery.github.io/instant_pot/"
# Live Site
url = "https://www.amazon.sa/Apple-iPhone-Pro-Max-256/dp/B0FQFHZF6L/ref=cs_sr_dp_2?pf_rd_p=0f3afb84-e9a2-4b42-9a8e-4a8362f2a679&pf_rd_r=Z0877GH33XK01XT9SE9A&sbo=RZvfv%2F%2FHxDF%2BO5021pAnSA%3D%3D&th=1"
headers = {
        "Accept-Language": "en-US,en;q=0.9",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36",
    }


# ====================== Scraping Amazon Webpage ===========================
response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.content, "html.parser")

# current price without currency as a float
price = float(
    soup.select_one("span.a-offscreen")
    .get_text()
    .split("SAR")[1]
    .replace(",", "")
)

# Get the product title
product_name = soup.select_one("div#titleSection").get_text()
product_clean_name = " ".join(product_name.split())

# Set the price below which you would like to get a notification
BUY_PRICE = 6000


# ====================== Send an Email ===========================
if price < BUY_PRICE:
    message = f"{product_clean_name} is on sale for ${price}!\n{url}"

    with smtplib.SMTP(os.environ["SMTP_ADDRESS"], port=587) as connection:
        connection.starttls()
        result = connection.login(os.environ["EMAIL_ADDRESS"], os.environ["EMAIL_PASSWORD"])
        connection.sendmail(
            from_addr=os.environ["EMAIL_ADDRESS"],
            to_addrs=os.environ["EMAIL_ADDRESS"],
            msg=f"Subject:Amazon Price Alert!\n\n{message}".encode("utf-8")
        )