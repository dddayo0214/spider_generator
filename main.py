import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("爬蟲生產器")
root.geometry("800x500")

steps = []

# 步驟容器
step_container = tk.Frame(root)
step_container.grid(row=1, column=0, columnspan=5, sticky="w")

URL = tk.Entry(step_container, width = 12)
URL.grid(row=1, column=0, padx=5, pady=5)

# 新增步驟
def add_step():
    row = len(steps) + 2

    action_var = tk.StringVar(value="click")
    action = ttk.Combobox(
        step_container,
        textvariable=action_var,
        values=["click", "send_keys", "sleep"],
        width=12
    )
    action.grid(row=row, column=0, padx=5, pady=5)

    by_var = tk.StringVar(value="ID")
    by = ttk.Combobox(
        step_container,
        textvariable=by_var,
        values=["ID", "CLASS_NAME", "XPATH", "NAME"],
        width=15
    )
    by.grid(row=row, column=1, padx=5, pady=5)

    value = tk.Entry(step_container, width=20)
    value.grid(row=row, column=2, padx=5, pady=5)

    input_box = tk.Entry(step_container, width=20)
    input_box.grid(row=row, column=3, padx=5, pady=5)
    
    tk.Label(step_container, text="動作").grid(row=row, column=0)
    action.grid(row=row, column=1)

    tk.Label(step_container, text="定位").grid(row=row, column=2)
    by.grid(row=row, column=3)

    tk.Label(step_container, text="元素值").grid(row=row, column=4)
    value.grid(row=row, column=5)
    
    tk.Label(step_container, text="輸入").grid(row=row, column=6)
    input_box.grid(row=row, column=7)

    steps.append({
        "action": action_var,
        "by": by_var,
        "value": value,
        "input": input_box
    })


# 產生程式碼
def generate_code():

    code = """import os
import json
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import Select
from selenium.webdriver.chrome.options import Options
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

chrome_options = Options()
chrome_options.add_experimental_option("detach", True)
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=chrome_options)
driver.get('https://www.mvdis.gov.tw/m3-emv-trn/exm/locations#')
"""

    for step in steps:

        action = step["action"].get()
        by = step["by"].get()
        value = step["value"].get()
        input_text = step["input"].get()

        if action == "click":
            code += f'driver.find_element(By.{by}, "{value}").click()\n'

        elif action == "send_keys":
            code += f'driver.find_element(By.{by}, "{value}").send_keys("{input_text}")\n'

        elif action == "sleep":
            code += f'time.sleep({input_text})\n'

    with open("crawler.py", "w", encoding="utf-8") as f:
        f.write(code)


# 按鈕
tk.Button(root, text="新增步驟", command=add_step).grid(row=0, column=0, padx=10, pady=10, sticky="w")
tk.Button(root, text="產生程式碼", command=generate_code).grid(row=0, column=1, padx=10)

root.mainloop()