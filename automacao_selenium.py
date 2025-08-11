#Automação com Selenium: Preencher Formulário 
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

options = webdriver.ChromeOptions()
options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=options)
driver.get("https://www.selenium.dev/selenium/web/web-form.html")

wait = WebDriverWait(driver, 10)

campo_nome = wait.until(EC.visibility_of_element_located((By.ID, "my-text-id")))
campo_nome.send_keys("Nome")

campo_senha = wait.until(EC.visibility_of_element_located((By.NAME, "my-password")))
campo_senha.send_keys("Senha1234")

campo_texto = wait.until(EC.visibility_of_element_located((By.NAME, "my-textarea")))
campo_texto.send_keys("Qualquer tipo de texto")

campo_disabled = wait.until(EC.presence_of_element_located((By.NAME, "my-disabled")))
driver.execute_script("arguments[0].removeAttribute('disabled')", campo_disabled)
campo_disabled.send_keys("Está ativo agora")

campo_readonly = wait.until(EC.presence_of_element_located((By.NAME, "my-readonly")))
driver.execute_script("arguments[0].removeAttribute('readonly')", campo_readonly)
campo_readonly.clear()
campo_readonly.send_keys("Modificado")

campo_selecionar = wait.until(EC.element_to_be_clickable((By.NAME, "my-select")))
campo_selecionar.find_element(By.CSS_SELECTOR, "option[value='2']").click()

campo_datalist = wait.until(EC.visibility_of_element_located((By.NAME, "my-datalist")))
campo_datalist.send_keys("Seattle")

campo_file = wait.until(EC.visibility_of_element_located((By.NAME,"my-file")))
campo_file.send_keys("/Users/macbookpro/Documents/desafios/desafios.txt")

campo_checkbox = wait.until(EC.visibility_of_element_located((By.ID, "my-check-1")))
campo_checkbox.click()

campo_checkbox = wait.until(EC.visibility_of_element_located((By.ID, "my-check-2")))
campo_checkbox.click()

campo_bolinha = wait.until(EC.visibility_of_element_located((By.ID, "my-radio-2")))
campo_bolinha.click()

campo_cor = wait.until(EC.element_to_be_clickable((By.NAME, "my-colors")))
campo_cor.send_keys("#9b111e")

campo_data = wait.until(EC.visibility_of_element_located((By.NAME, "my-date")))
campo_data.send_keys("08/11/2025")

campo_range = wait.until(EC.visibility_of_element_located((By.NAME, "my-range")))
driver.execute_script("arguments[0].value = 8; arguments[0].dispatchEvent(new Event('input'))", campo_range)

submit = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "button[type='submit']")))
submit.click()