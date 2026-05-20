import requests
import matplotlib.pyplot as plt 
from bs4 import BeautifulSoup   
def read_grid_from_url(url):
    response = requests.get(url)
    print(response.status_code)  
    soup = BeautifulSoup(response.text, 'html.parser')
    grid = []
    for table in soup.find_all('table'):
        for row in table.find_all('tr'):
            grid.append([cell.get_text() for cell in row.find_all('td')])
    print(grid)    
    
    for row in grid:
            if "x-coordinate" in row or "character" in row or "y-coordinate" in row:
                continue 
            else:
                print("row",row)  
                x = int(row[0])  
                y = int(row[2]) 
                char = row[1] 
                plt.text(x, y, char)  
                plt.xlim(0, 90)  
                plt.ylim(0, 90)  
                plt.gca().set_aspect('equal', adjustable='box')  
    plt.show()  
                        
url = "https://docs.google.com/document/d/e/2PACX-1vSvM5gDlNvt7npYHhp_XfsJvuntUhq184By5xO_pA4b_gCWeXb6dM6ZxwN8rE6S4ghUsCj2VKR21oEP/pub"
read_grid_from_url(url)