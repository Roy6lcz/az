"""
导入selenium模块
"""
import time
#导入selenium驱动
from selenium import webdriver
#手动加载驱动
from selenium.webdriver.edge.service import Service
#浏览器驱动的位置
driver_path=r"C:\Users\软件测试\AppData\Local\Programs\Python\Python312\msedgedriver.exe";
servrice=Service(driver_path);
#获取浏览器驱动
driver=webdriver.Edge(service=servrice)
#建立访问的网址
url="https://www.baidu.com/";
#打开网址
driver.get(url);
#等待
time.sleep(2);
#关闭驱动
driver.quit();
quit
"""
#获取浏览器驱动
driver=webdriver.Edge();
#建立访问的网址
url="https://www.baidu.com/";
#打开网址
driver.get(url);
#等待
time.sleep(2);
#关闭驱动
driver.quit();
"""