
from time import sleep
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from docx import Document
from docx.shared import Inches
import os
from time import sleep


# Crear un documento Word
document = Document()

# Ruta donde se guardarán los documentos

directorio_actual = os.path.dirname(os.path.realpath(__file__))

RUTA_DOCUMENTOS = os.path.join(directorio_actual, "Evidencias")
#RUTA_DOCUMENTOS = r"Evidencias"




def guardar_documento(document,NombreDoc):
    ruta_documento = NombreDoc
    document.save(ruta_documento)

def tomar_captura(driver, nombre_archivo):
    path = os.path.join(os.getcwd(), nombre_archivo)
    driver.save_screenshot(path)
    return path

def agregar_captura_al_documento(document, path_imagen, descripcion="Captura de pantalla"):
    document.add_paragraph(descripcion)
    document.add_picture(path_imagen, width=Inches(5))

def manejar_excepcion(NombreDoc,driver, texto_excepcion,tipo):
    try:
        
        excepcion = WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located((By.XPATH, f"//{tipo}[contains(text(), '{texto_excepcion}')]"))
        )
        if excepcion.is_displayed():
            print(f"Excepción encontrada: {texto_excepcion}. Deteniendo el flujo.")
            driver.execute_script("arguments[0].scrollIntoView(true);", excepcion)
            sleep(1) 
            nombre_captura = "captura_excepcion.png"
            path_captura = tomar_captura(driver, nombre_captura)
            agregar_captura_al_documento(document, path_captura, f"Excepción: {texto_excepcion}")
            
            
            guardar_documento(document,NombreDoc)
            driver.quit()
            exit()
    except TimeoutException:
        print(f"No se encontró la excepción: {texto_excepcion}. Continuando con el flujo.")

def CapturarEvidencias(NombreDoc,driver,Comentario):
    sleep(1) 
    nombre_captura = "captura_excepcion.png"
    path_captura = path = os.path.join(os.getcwd(), nombre_captura)
    driver.save_screenshot(path)
    agregar_captura_al_documento(document, path_captura, f"{Comentario}")
    guardar_documento(document,NombreDoc)



