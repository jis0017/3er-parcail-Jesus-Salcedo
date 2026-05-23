import json

datos = {
    "abre":{
        'calculadora':'calc.exe',
        'bloc de notas':'notepad.exe',
        'paint':'mspaint.exe',
        'word':r'C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE'
    

    }
    
}

with open('comando.json','w',encoding='utf-8') as archivo:
    json.dump(datos,archivo,indent=4,ensure_ascii=False)