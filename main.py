import pyautogui
import time
from getpass import getpass

# Configuração do PyAutoGUI
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.5  # Pequena pausa entre os comandos

# Solicitar o e-mail
email = input("Digite o seu e-mail do Portal do Aluno Senac: ")

# Solicitar a senha (fica oculta)
senha = getpass("Digite sua senha: ")

# Endereço do Portal
url_portal = "https://cloud.plataforma.senac.br/senacportalaluno/#/login?returnUrl="

print()
print("A automação começará em 5 segundos...")
print("Não utilize o teclado ou o mouse durante a automação.")
time.sleep(5)

# Abrir o menu Iniciar
pyautogui.press("win")
time.sleep(1)

# Digitar Google Chrome
pyautogui.write("Google Chrome", interval=0.3)
time.sleep(1)

# Abrir o Chrome
pyautogui.press("enter")
time.sleep(5)

# Ir para a barra de endereços
pyautogui.hotkey("ctrl", "l")

# Digitar o endereço do portal
pyautogui.write(url_portal, interval=0.10)

# Pressionar Enter
pyautogui.press("enter")

# Aguardar a página carregar
time.sleep(10)
pyautogui.click(x=705, y=266)
pyautogui.write(email,interval=0.10)
pyautogui.press(tab)
pyautogui.press("enter")
print("dados enviados para o portal do aluno.")
print("parabens essa e sua primeira de muitas automaçoes")