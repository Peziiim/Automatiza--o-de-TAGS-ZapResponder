from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException

from time import sleep

import re

email = ""
senha = ""
google = webdriver.Chrome()
wait = WebDriverWait(google, 10)
urlLogin = "https://app.zapresponder.com.br/auth/sign-in"
urlGrupos1 = "https://app.zapresponder.com.br/dashboard/contacts?page=1&limit=10&sortValue=%7B%7D&filter=%7B%22%24or%22%3Anull%2C%22etiquetas%22%3A%7B%22%24in%22%3A%5B%5D%7D%2C%22labels%22%3A%7B%22%24in%22%3A%5B%22628b874e-64fa-478e-acb7-778da46bcf5f%22%5D%7D%2C%22%24text%22%3Anull%7D&fromGroupId=6904a76b79aa44df04d884a4"

urlGrupos = re.sub(r"(limit=)\d+", r"\g<1>250", urlGrupos1)

try:
    google.get(urlLogin)
    wait = WebDriverWait(google, 10)
    

    botoes = wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "chakra-input")))
    clickLogin = wait.until(EC.element_to_be_clickable((By.XPATH, "//*[contains(text(), 'Entrar')]")))

    botoes[0].send_keys(email)
    botoes[1].send_keys(senha)
    clickLogin.click()
    sleep(2)

    google.get(urlGrupos)
    sleep(2)

    container = wait.until(EC.presence_of_all_elements_located((By.XPATH, "//tr[@class='css-1if8wkv']")))
    buttons = wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "button.chakra-menu__menu-button.css-kjvu41")))

    print(f"Encontrados {len(buttons)} botões.")
    
    for i in range(len(buttons)):
        
        container = wait.until(EC.presence_of_all_elements_located((By.XPATH, "//tr[@class='css-1if8wkv']")))
        buttons = wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "button.chakra-menu__menu-button.css-kjvu41")))
        
        ActionChains(google).move_to_element(container[i]).perform()
        wait.until(EC.element_to_be_clickable((By.XPATH, f"(//button[contains(@class, 'chakra-menu__menu-button')])[{i+2}]"))).click()
        
        
        editar = wait.until(EC.element_to_be_clickable((By.XPATH, "//*[contains(text(), 'Editar')]")))
        print(editar.text + " ta funcionando o editar")
        editar.click()
        
        
        tag = wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "chakra-react-select__input")))
        print(f"Encontrados {len(tag)} inputs.")
        tag[2].click()
        tag[2].send_keys("Cliente Tráfego")
        
        
        selectTag = wait.until(EC.presence_of_all_elements_located((By.XPATH, "//*[contains(text(), 'Cliente Tráfego')]")))
        selectTag[1].click()
        
        
        body = wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
        body.click()
        
        btnSalvarEtiqueta = wait.until(EC.element_to_be_clickable((By.XPATH, "//*[contains(text(), 'Salvar contato')]")))
        btnSalvarEtiqueta.click()
        

finally:
    print("acabo")
    google.quit()
