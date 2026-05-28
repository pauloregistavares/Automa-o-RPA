import pyautogui 
import pandas as df
import time
#acessar o chorome e acessar o site;
pyautogui.PAUSE = 0.7
pyautogui.press('win')
pyautogui.write('Chrome')
pyautogui.press('enter')
pyautogui.write('https://dlp.hashtagtreinamentos.com/python/intensivao/login')
pyautogui.press('enter')
time.sleep(3)

#fazer o cadrasto com email e senha;
pyautogui.click(x=689, y=373)
pyautogui.write('paulo123@gmail.com')
pyautogui.press('tab')
pyautogui.write('paulo2014z')
pyautogui.click(x=984, y=533)
pyautogui.click(x=984, y=533)
time.sleep(3)
#importar a base de dados;
Tabela_Pro = df.read_csv('produtos.csv')

#cadrastar o primeiro produto;

for linha in Tabela_Pro.index:
    #codigo
    codigo = str(Tabela_Pro.loc[linha, 'codigo'])
    pyautogui.click(x=671, y=257)
    pyautogui.write(codigo)
    pyautogui.press('tab')

    #marca
    marca = str(Tabela_Pro.loc[linha, 'marca'])
    pyautogui.write(marca)
    pyautogui.press('tab')

    #tipo
    tipo = str(Tabela_Pro.loc[linha, 'tipo'])
    pyautogui.write(tipo)
    pyautogui.press('tab')

    #categoria
    categoria = str(Tabela_Pro.loc[linha, 'categoria'])
    pyautogui.write(categoria)
    pyautogui.press('tab')

    #preco_unitario
    preco_unitario = str(Tabela_Pro.loc[linha, 'preco_unitario'])
    pyautogui.write(preco_unitario)
    pyautogui.press('tab')

    #custo
    custo = str(Tabela_Pro.loc[linha, 'custo'])
    pyautogui.write(custo)
    pyautogui.press('tab')

    #obs
    obs = str(Tabela_Pro.loc[linha, 'obs'])
    if obs != 'nan':
        pyautogui.write(obs)
    pyautogui.press('tab')
    pyautogui.press('enter')
#cadrastar o restante dos produtos;