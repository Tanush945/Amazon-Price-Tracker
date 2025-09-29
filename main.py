import requests
from bs4 import BeautifulSoup
import os

parameters = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/105.0.0.0 Safari/537.36/8mqTxTuL-47",
    "Accept-Language": "en-US,en-IN;q=0.9,en;q=0.8",
}
link="https://www.amazon.in/Echo-Dot-4th-Gen-Blue/dp/B084KSRFXJ/ref=sr_1_1?crid=2PEA6S99LGQYW"
response = requests.get(link, headers=parameters)
amazon_web_page = response.text

soup = BeautifulSoup(amazon_web_page, 'lxml')
product_name = soup.find(name="span", id="productTitle").text
product_current_price = float(soup.find(name="span", class_="a-offscreen").text.replace(',', '').replace('₹', ''))
product_current_price_int = int(product_current_price)
target_price = 2299

def send_sms():
    client = Client('client code', 'coient code part 2')

    message = client.messages \
                    .create(
                     body=f"{product_name} is now ₹{product_current_price}\n{link}",
                     from_='+12673824877',
                     to='+919999081767'
                 )
    print(message.sid)
if product_current_price_int<target_price or product_current_price_int==target_price:
    send_sms()

print(product_current_price)

