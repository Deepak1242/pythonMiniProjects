from bs4 import BeautifulSoup
import requests

response = requests.get("https://www.empireonline.com/movies/features/best-movies-2/")

movie_data = response.text

soup = BeautifulSoup(movie_data,'html.parser')

movie_name = soup.findAll(name = 'h3', class_='listicleItem_listicle-item__title__BfenH')

list1 = []
for i in movie_name:
    list1.append(i.getText())

movies = list1[::-1]


with open('Best movies ever.txt', mode='w') as file:
    for i in movies:
        file.write(f'{i}\n')





















#
# with open('website.html') as web:
#     content = web.read()
#
# soup = BeautifulSoup(content,'html.parser')
#
# # print(soup.title.string)
#
# # print(soup.prettify())
#
# # print(soup.a)
#
# all_anchor_tag = soup.findAll(name = 'a')
#
# for tag in all_anchor_tag:
#     print(tag.getText())
#     print(tag.get("href"))
#
#
# heading = soup.find(id = 'name' )
# print(heading)
# print(soup.find(name = 'h3', class_ = "heading" ))
#
# print(soup.select_one(selector='p a'))