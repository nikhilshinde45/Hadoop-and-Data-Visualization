from bs4 import BeautifulSoup

file_path = "pict.html" 

with open(file_path, "r", encoding="utf-8") as f:
    soup = BeautifulSoup(f, "html.parser")

toppers = soup.find_all('div', class_='product-item')

print(f"{'NAME':<25} | {'SGPA':<6} | {'RANK'}")
print("-" * 45)

for person in toppers:
    # Grab the name
    name_tag = person.find('h4', class_='product-title')
    if not name_tag:
        continue
    name = name_tag.get_text(strip=True)
    
    # Grab all the data boxes
    data_boxes = person.find_all('div', class_='product-price')
    
    # A valid student profile has exactly 8 boxes (4 labels + 4 values)
    # Box 6 is the SGPA value, Box 7 is the Rank value
    if len(data_boxes) == 8:
        sgpa = data_boxes[6].get_text(strip=True)
        rank = data_boxes[7].get_text(strip=True)
        
        print(f"{name:<25} | {sgpa:<6} | {rank}")