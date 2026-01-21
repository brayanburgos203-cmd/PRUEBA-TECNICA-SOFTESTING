from selenium import webdriver
from time import sleep
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoAlertPresentException, TimeoutException, WebDriverException

import os

import Metodos
from datetime import datetime
import logging
import random




telefono = int("30000" + str(random.randint(80000, 95000)))

chrome_options = Options()
driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()), options=chrome_options)
wait = WebDriverWait(driver, 50)






def obtener_nombre_documento():
    directorio_actual = os.path.dirname(os.path.realpath(__file__))
    RUTA_DOCUMENTOS = os.path.join(directorio_actual, "Evidencias")
    fecha_hora_actual = datetime.now().strftime("%Y%m%d_%H%M%S")
    return os.path.join(RUTA_DOCUMENTOS, f"DIGICREDITO{fecha_hora_actual}.docx")

NombreDoc= obtener_nombre_documento()

def Prueba_ternica():
    try:
        
        driver.maximize_window()
        driver.implicitly_wait(2)
        driver.get('https://demoqa.com/automation-practice-form')
        driver.execute_script("document.body.style.zoom='40%'")
        Metodos.CapturarEvidencias(NombreDoc,driver,"INGRESANDO AL MENU")
        wait.until(EC.visibility_of_element_located((By.XPATH, "//span[contains(text(), 'Practice Form')]")))
        driver.find_element(By.XPATH,"//span[contains(text(), 'Practice Form')]").click()
        wait.until(EC.visibility_of_element_located((By.ID, "firstName")))
        driver.find_element(By.ID, 'firstName').send_keys('BRAYAN')
        driver.find_element(By.ID, 'lastName').send_keys('BURGOS')
        driver.find_element(By.ID, 'userEmail').send_keys('PRUEBA@FOTFTESTING.COM')
        Metodos.CapturarEvidencias(NombreDoc,driver,"INGRESANDO INFORMACION")
        driver.find_element(By.XPATH, "//label[text()='Male']").click()
        driver.find_element(By.ID, 'userNumber').send_keys(telefono)
        input_subject = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.ID, "subjectsInput"))
        )

        input_subject.send_keys("history")
        input_subject.send_keys(Keys.ENTER)
        sleep(2)
        driver.find_element(By.XPATH, "//label[text()='Sports']").click()
        directorio_actual = os.path.dirname(os.path.realpath(__file__))
        RudaDoc = os.path.join(directorio_actual, "prueba.png")
        driver.find_element(By.ID, 'uploadPicture').send_keys(RudaDoc)
        driver.find_element(By.ID, 'currentAddress').send_keys('NORTE DE BOGOTA')
        sleep(2)
        driver.find_element(By.XPATH,"//div[contains(text(), 'Select State')]").click()
        driver.find_element(By.XPATH,"//div[contains(text(), 'NCR')]").click()
        sleep(2)
        driver.find_element(By.XPATH,"//div[contains(text(), 'Select City')]").click()
        driver.find_element(By.XPATH,"//div[contains(text(), 'Delhi')]").click()
        Metodos.CapturarEvidencias(NombreDoc,driver,"INGRESANDO INFORMACION")
       

        driver.find_element(By.ID, 'submit').click()
        sleep(2)
        Metodos.CapturarEvidencias(NombreDoc,driver,"GUARDANDO INFORMACION")
        driver.find_element(By.ID, 'closeLargeModal').click()

    
    except NoAlertPresentException as e:
        Metodos.CapturarEvidencias(NombreDoc,driver,f"ERROR EN Prueba_ternica -No se encontró ninguna alerta\n{e}")
    except TimeoutException as e:
        Metodos.CapturarEvidencias(NombreDoc,driver,f"ERROR EN Prueba_ternica-la espera de la alerta excede el tiempo máximo\n{e}") 
    except WebDriverException as e:
        Metodos.CapturarEvidencias(NombreDoc,driver,f"ERROR EN Prueba_ternica -Error con el webDriver\n{e}")
    except Exception as e:
        Metodos.CapturarEvidencias(NombreDoc,driver,f"ERROR EN Prueba_ternica\n{e}")

        

Prueba_ternica()



  



    

