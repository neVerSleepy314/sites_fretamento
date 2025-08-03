import sys

# CNPJ será o primeiro argumento após o nome do script
if len(sys.argv) > 1:
    CNPJ = sys.argv[1]
    print("CNPJ recebido:", CNPJ)
else:
    CNPJ = None
    print("Nenhum CNPJ foi recebido.")


import time
from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.edge.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.microsoft import EdgeChromiumDriverManager

def driver_options():
    options = Options()
    options.add_argument("start-maximized")
    options.add_argument('--disable-blink-features=AutomationControlled')
    options.add_argument('--profile-directory=Profile 1')
    options.add_argument("--disable-notifications")
    options.add_argument("--incognito")
    service = Service(EdgeChromiumDriverManager().install())
    driver = webdriver.Edge(service=service, options=options)
    driver.set_page_load_timeout(30)
    print("Driver setup ok...")
    return driver

def open_site(driver, website):
    try:
        print(f'Opening site: {website}')
        driver.get(website)
        print('Open Successful')
    except Exception as e:
        print(f"Error in Opening site: {e}")

# Main block
try:
    driver = driver_options()
    print('Driver initialized successfully.')

    open_site(driver, website='https://www.jucesponline.sp.gov.br/pesquisa.aspx')    
    time.sleep(8)
    x = driver.find_element(By.XPATH, "/html/body/div[2]/form/div[3]/div/div/div[1]/div/input[1]")
    x.send_keys('17.544.894/0001-83')

    open_site(driver, website='https://servicos.receita.fazenda.gov.br/servicos/cnpjreva/cnpjreva_solicitacao.asp')
    time.sleep(8)

    open_site(driver, website='https://www10.fazenda.sp.gov.br/CertidaoNegativaDeb/Pages/ValidacaoCertidaoNegativa.aspx')
    time.sleep(8)

    open_site(driver, website='https://www.dividaativa.pge.sp.gov.br/sc/pages/crda/emitirCrda.jsf')
    time.sleep(8)

    open_site(driver, website='http://servicos.receita.fazenda.gov.br/Servicos/certidaointernet/PJ/Consultar')
    time.sleep(8)

    open_site(driver, website='https://consulta-crf.caixa.gov.br/consultacrf/pages/consultaEmpregador.jsf')
    time.sleep(8)

    open_site(driver, website='https://cadastur.turismo.gov.br/hotsite/#!/public/sou-turista/inicio')
    time.sleep(8)

    open_site(driver, website='http://www8.receita.fazenda.gov.br/SimplesNacional/aplicacoes.aspx?id=21')
    time.sleep(8)

    open_site(driver, website='https://www.tse.jus.br/eleitor/certidoes/certidao-de-quitacao-eleitoral')
    time.sleep(8)

    open_site(driver, website='https://www.ipva.fazenda.sp.gov.br/ipvanet_consulta/consulta.aspx')
    time.sleep(8)

except Exception as e:
    print(f"Error: {e}")
finally:
    if 'driver' in locals():
        driver.quit()
        print("Driver closed.")
    input("Pressione Enter para encerrar...")  # Mantém o terminal aberto para leitura
