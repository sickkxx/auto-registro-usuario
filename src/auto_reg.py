import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC

class AutoReg:
    def __init__(self):
        self.driver = webdriver.Firefox()
        self.driver.maximize_window()
        self.wait = WebDriverWait(self.driver, 10)
        self.usuarios = pd.read_csv("../dados/usuarios_dados.csv")

    def abrir_formulario(self):
        self.driver.get("https://test-automation-practice.com.br/forms")

    def preencher_inputs(self, seletor, valor):
        campo = self.wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, seletor))
        )
        campo.clear()
        campo.send_keys(valor)

    def inserir_usuario(self):
        for i, usuario in self.usuarios.iterrows():
            self.wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "form[class='space-y-6']"))
            )

            self.driver.execute_script("window.scrollBy(0, 800);")

            self.preencher_inputs("input[data-testid='input-firstName']", usuario["NOME"])
            self.preencher_inputs("input[data-testid='input-lastName']", usuario["SOBRENOME"])
            self.preencher_inputs("input[data-testid='input-email']", usuario["EMAIL"])
            self.preencher_inputs("input[data-testid='input-phone']", usuario["TELEFONE"])
            self.preencher_inputs("input[data-testid='input-cpf']", usuario["CPF"])

            selecao_genero = self.wait.until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, "[data-testid='select-gender']"))
            )
            selecao_genero.click()

            self.wait.until(
                lambda d: selecao_genero.get_attribute("data-state") == 'open'
            )

            opcoes_genero = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, f'//div[@role="option" and contains(.,"{usuario["GENERO"]}")]'))
            )
            opcoes_genero.click()

            endereco = f"{usuario['RUA']}, {usuario['NUMERO']}"

            self.preencher_inputs("input[data-testid='input-address']", endereco)
            self.preencher_inputs("input[data-testid='input-city']", usuario["CIDADE"])

            selecao_estado = self.wait.until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, "[data-testid='select-state']"))
            )
            selecao_estado.click()

            self.wait.until(
                lambda d: selecao_estado.get_attribute("data-state") == 'open'
            )

            opcoes_estado = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, f"//div[@role='option' and contains(.,'{usuario['ESTADO']}')]"))
            )
            opcoes_estado.click()

            self.preencher_inputs("[data-testid='input-zipCode']", usuario["CEP"])
            self.preencher_inputs("input[data-testid='input-password']", usuario["SENHA"])
            self.preencher_inputs("input[data-testid='input-confirmPassword']", usuario["SENHA"])

            botao_enviar = self.driver.find_element(By.CSS_SELECTOR, "button[data-testid='btn-submit']")
            botao_enviar.click()


    def fechar_navegador(self):
        self.driver.quit()