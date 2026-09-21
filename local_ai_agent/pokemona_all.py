import requests
import csv
import os
pokemon=True
poki_pedia={}
if pokemon ==True:
    for i in range(1,400):
        poki_api='https://pokeapi.co/api/v2/pokemon/'+str(i)
        poki_all_response=requests.get(poki_api)

        data=poki_all_response.json()

        name=data['name']
        type=[t['type']['name'] for t in data['types']]
        ablities= [ab['ability']['name'] for ab in data['abilities']]
        poki_pedia[i]={
            'id':i,
                    'name':name,
                    'types':type,
                    '2name':ablities
        }
    print(poki_pedia)


#csvfile

filename='pokemon_csv.csv'

existing_id=set()

if os.path.exists(filename):
    with open(filename, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            existing_id.add(int(row["id"]))
mode = "a" if os.path.exists(filename) else "w"

    
with open(filename, mode, newline="", encoding="utf-8") as file:
    field_names = ['id', 'name', 'types', 'abilities']
    writer = csv.DictWriter(file, fieldnames=field_names)

    if mode=='w':
        writer.writeheader()

    for value in poki_pedia.values():
        if value['id'] in existing_id:
            continue
        writer.writerow({
    "id": value['id'],
    "name": value['name'],
    "types": ",".join(value['types']),        # convert list → string
    "abilities": ",".join(value['2name'])     # fix key name
})
        
print('csv updated successfully!')