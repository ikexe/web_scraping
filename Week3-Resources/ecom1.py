from bs4 import BeautifulSoup
import requests

url = 'https://webscraper.io/test-sites/e-commerce/allinone'
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')
#name, price, descrption, rating

products = soup.find_all('div', class_ = 'col-sm-4 col-lg-4 col-md-4')
for product in products:
    name = product.find('a', class_ = 'title').text
    price = product.find('h4', class_ = 'price float-end card-title pull-right').text
    description = product.find('p', class_ = 'description card-text').text
    reviews = product.find('span', itemprop = 'reviewCount').text
    rating = product.find('p', {'data-rating': True})['data-rating']
    
    print(f'Name: {name}')
    print(f'Price: {price}')
    print(f'Description: {description}')
    print(f'Rating: {rating} stars with {reviews} reviews')
    print('---')