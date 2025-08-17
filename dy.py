from openpyxl.reader.excel import load_workbook
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import random
import os
import re

'''
程序参考原文地址：https://blog.csdn.net/Ariadna/article/details/149104993
原文作者：龙潜月七
在作者的基础上作了以下修改：
1.增加了自动收藏、点赞、评论功能
2.从Excel自动读取小红书笔记地址和随机一条评论内容
3.部分电脑判MyBrowser.exe为木马程序，所以去掉了。
'''


def open_douyin_with_user_data(url, comment, flag):
    try:
        # 1. 基础配置 - 浏览器选项
        chrome_options = Options()

        # 指定用户数据目录（保留浏览器指纹和登录状态）
        user_data_dir = os.path.join(os.getcwd(), "UserData")
        if not os.path.exists(user_data_dir):
            os.makedirs(user_data_dir)
        chrome_options.add_argument(f"--user-data-dir={user_data_dir}")

        # 2. 反检测核心配置 - 隐藏WebDriver特征
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")  # 隐藏自动化标识
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])  # 排除自动化开关

        # 3. 模拟真实浏览器环境
        # 设置高版本User-Agent
        user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/116.0.0.0 Safari/537.36"
        chrome_options.add_argument(f"user-agent={user_agent}")

        # 指定本地Chrome浏览器二进制文件路径（当前目录下的mychrome.exe）
        chrome_binary_path = os.path.join(os.getcwd(), "MyBrowser.exe")
        if os.path.exists(chrome_binary_path):
            chrome_options.binary_location = chrome_binary_path
        else:
            print(f"警告: 未找到{chrome_binary_path}，将使用系统默认谷歌浏览器。")
            print(f"下载地址：https://www.google.cn/intl/zh-CN/chrome")

        # 4. 浏览器环境优化
        chrome_options.add_argument("--disable-gpu")  # 禁用GPU加速
        chrome_options.add_argument("--disable-features=IsolateOrigins,site-per-process")  # 禁用站点隔离
        chrome_options.add_argument(f"--window-size={random.randint(1366, 1920)},{random.randint(768, 1080)}")  # 随机窗口尺寸
        chrome_options.add_argument("--start-maximized")  # 最大化窗口（可选）

        # 5. 驱动配置（当前目录下的chromedriver）
        chrome_driver_path = os.path.join(os.getcwd(), "chromedriver.exe")
        if not os.path.exists(chrome_driver_path):
            raise FileNotFoundError(f"未找到驱动文件: {chrome_driver_path}")
        service = Service(chrome_driver_path)

        # 6. 创建浏览器驱动
        driver = webdriver.Chrome(service=service, options=chrome_options)
        driver.maximize_window()

        # 7. 注入JavaScript隐藏WebDriver特征
        driver.execute_cdp_cmd("Page.addScriptToEvaluateOnNewDocument", {
            "source": """
                // 隐藏webdriver属性
                Object.defineProperty(navigator, 'webdriver', {
                    get: () => undefined
                });

                // 模拟Chrome浏览器属性
                window.navigator.chrome = {
                    runtime: {},
                    browser: {
                        getVersion: () => '116.0.5845.141'
                    }
                };

                // 模拟媒体设备
                navigator.mediaDevices = {
                    getDevices: () => Promise.resolve([])
                };

                // 模拟WebGL指纹（可选，增强反检测）
                const getParameter = WebGLRenderingContext.getParameter;
                WebGLRenderingContext.prototype.getParameter = function(parameter) {
                    if (parameter === 37445) { // UNMASKED_VENDOR_WEBGL
                        return 'Intel Open Source Technology Center';
                    }
                    if (parameter === 37446) { // UNMASKED_RENDERER_WEBGL
                        return 'Mesa DRI Intel(R) HD Graphics 630 (Kaby Lake GT2)';
                    }
                    return getParameter.call(this, parameter);
                };
            """
        })

        # 8. 打开指纹检测页面验证配置
        driver.get(url)
        print("已打开指纹检测页面，请查看检测结果")
        wait = WebDriverWait(driver, 15)
        # 9. 模拟人机行为 - 滚动和延时，第一次需要完成登录
        for _ in range(2):
            scroll_height = driver.execute_script("return document.body.scrollHeight")
            driver.execute_script(f"window.scrollTo(0, {random.randint(0, scroll_height)})")
            time.sleep(random.uniform(1, 6))  # 随机延时，模拟人类操作

        # 10. 模拟登录
        try:
            login_btn = driver.find_element(By.XPATH, "//*[contains(text(),'登录')]")
            if login_btn:
                login_btn.click()
                print("已点击登录按钮")
                time.sleep(random.uniform(2, 4))
        except Exception as e:
            print("未获取到登录按钮元素:", e)

        try:
            password_btn = driver.find_element(By.XPATH, "//*[contains(text(),'密码登录')]")
            if password_btn:
                password_btn.click()
                print("已点击密码登录按钮")
                time.sleep(random.uniform(2, 15))
        except Exception as e:
            print("未获取到密码登录按钮元素:", e)
        cell_phone = driver.find_element(By.XPATH, "//input[@type='tel']")
        cell_phone.send_keys("13978769766")
        time.sleep(random.uniform(2, 4))
        password_btn = driver.find_element(By.XPATH, "//input[@type='password']")
        password_btn.send_keys("Htx54179")
        time.sleep(random.uniform(2, 4))

        login_btn_password = driver.find_element(By.XPATH, "//*[contains(text(),'登录')]")
        if login_btn_password:
            print("2222222222222222===============2222222222222222")
            time.sleep(random.uniform(2, 4))
            login_btn_password.click()
        else:
            print("===============11111111未获取到登录按钮元素")


        wait = WebDriverWait(driver, 15)
        # 11. 打印页面检测结果
        # print(driver.page_source)
        '''
        # print(driver.find_element(By.ID,'detail-desc').text)
        
        # 11. 模拟点赞
        like_lottie = driver.find_element(By.XPATH,
                                          '/html/body/div[2]/div[1]/div[2]/div[2]/div/div[1]/div[4]/div[3]/div/div/div[1]/div[2]/div/div[1]/span[1]/span[1]')
        like_lottie.click()
        print('like_lottie=', like_lottie)
        time.sleep(random.uniform(2, 4))
        # 12. 模拟收藏
        collect_coin = driver.find_element(By.ID, 'note-page-collect-board-guide')
        collect_coin.click()
        print('collect_coin=', collect_coin)
        time.sleep(random.uniform(2, 4))
        # 13. 模拟评论
        try:
            content_input = driver.find_element(By.CLASS_NAME, "content-edit")
        except:
            content_input = driver.find_element(By.CLASS_NAME, "chat-wrapper")
        content_input.click()
        print('content_input=', content_input)
        time.sleep(random.uniform(2, 4))
        content_textarea = driver.find_element(By.ID, 'content-textarea')
        print('content_textarea=', content_textarea)
        content_textarea.send_keys(comment)
        btn_submit = driver.find_element(By.XPATH, "//*[contains(text(),'发送')]")
        btn_submit.click()
        time.sleep(random.uniform(2, 4))
        # 14. 最后一条记录的时候模拟退出登录
        if flag:
            information_wrapper = driver.find_element(By.XPATH, "//*[contains(text(),'更多')]")
            print('information_wrapper=', information_wrapper)
            information_wrapper.click()
            time.sleep(random.uniform(2, 4))
            btn_logout = driver.find_element(By.XPATH, "//*[contains(text(),'退出登录')]")
            btn_logout.click()
            print('btn_logout=', btn_logout)
        # btn_submit
        # 保持窗口打开，手动查看检测结果
        #保存截图
        local_time = time.localtime()
        formatted_time = time.strftime("%Y-%m-%d", local_time)

        if not os.path.exists(formatted_time):
            os.mkdir(formatted_time)
        formatted_time2 = time.strftime("%Y%m%d%H%M%S", local_time)
        driver.save_screenshot(formatted_time + "/" + str(formatted_time2) + "小红书.png")
        time.sleep(1)
        '''


    except Exception as e:
        print(f"出现错误: {e}")
    finally:
        if 'driver' in locals():
            driver.quit()
            print("浏览器已关闭")


# 获取评论
def get_comment_date():
    # 加载 Excel 文件
    wb = load_workbook('模板.xlsx')
    ws = wb.active  # 或 wb['Sheet1'] 指定具体工作表
    column_values = []
    for col in ws.iter_cols(min_col=2, max_col=2):  # 第2列
        column_values = [cell.value for cell in col if cell.value is not None]
    return column_values


# 获取连接地址
def get_url():
    # 加载 Excel 文件
    wb = load_workbook('模板.xlsx')
    ws = wb.active  # 或 wb['Sheet1'] 指定具体工作表
    url_list = []
    for col in ws.iter_cols(min_col=1, max_col=1):  # 第1列
        for cell in col:
            if cell.value is not None:
                url = re.findall(r'https?://[^\s，,。]+', cell.value)
                url_list.append(url[0])
    return url_list


if __name__ == "__main__":
    flag = False
    '''
    url_list = get_url()  # 获取连接地址
    conment_list = get_comment_date()  # 获取评论
    for index, url in enumerate(url_list):
        # 最后一个的时候模拟退出登录
        if index + 1 == len(url_list):
            flag = True
        open_douyin_with_user_data(url, random.choice(conment_list), flag)
    '''
    url = 'https://www.douyin.com/'
    open_douyin_with_user_data(url, '', flag)