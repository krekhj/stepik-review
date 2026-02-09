# Задача 2 из урока 2.4
# Чтобы запустить код нужно установить только два пакета: selenium и webdriver-manager
# Установить можно либо из requirements.txt (см. README.md) или командой pip isntall selenium webdriver_manager

import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service 
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

def calc(x):
  return str(math.log(abs(12*math.sin(int(x)))))
import math

# Класс Service автоматически открывает/закрывает драйвер; executable_path - путь к драйверу, возвращаемый методом install() класса ChromeDriverManager из webdriver-manager
service = Service(executable_path=ChromeDriverManager().install())
driver = webdriver.Chrome(service=service) # Указываем в параметре service управляющий класс Service

driver.get("http://suninjuly.github.io/explicit_wait2.html")

# Ждем, когда значение станет "$100" и жмем кнопку
WebDriverWait(driver, 12).until(
    EC.text_to_be_present_in_element((By.ID, "price"), "$100")
)
driver.find_element(By.ID, "book").click()

# Выполнение математической задачи, кнопка 'отправить'
result = str(calc(int(driver.find_element(By.ID, "input_value").text))) # Выражение для получения результата, который запишется в input
math_input = driver.find_element(By.ID, "answer")
math_input.send_keys(result)
driver.find_element(By.ID, "solve").click()

# Задержка для того чтобы увидеть результат
time.sleep(5)