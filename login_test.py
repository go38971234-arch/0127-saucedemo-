import pytest
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE_URL = "https://www.saucedemo.com/"

@pytest.fixture
def driver():
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.get(BASE_URL)
    yield driver
    driver.quit()

# 🔥 테스트 데이터 (아이디, 비밀번호, 성공여부)
@pytest.mark.parametrize("username,password,should_login", [
    ("standard_user", "secret_sauce", True),
    ("problem_user", "secret_sauce", True),
    ("performance_glitch_user", "secret_sauce", True),
    ("error_user", "secret_sauce", True),
    ("visual_user", "secret_sauce", True),
    ("locked_out_user", "secret_sauce", False),
    ("invalid_user", "wrong_pass", False),
])
def test_login(driver, username, password, should_login):
    wait = WebDriverWait(driver, 10)
    #driver.get(BASE_URL)

    # 아이디 입력
    wait.until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys(username)

    # 비밀번호 입력
    wait.until(EC.visibility_of_element_located((By.ID, "password"))).send_keys(password)

    # 로그인 버튼 클릭
    wait.until(EC.element_to_be_clickable((By.ID, "login-button"))).click()

    if should_login:
        # ✅ 성공 시 상품 페이지 요소 확인
        inventory_title = wait.until(
            EC.visibility_of_element_located((By.CLASS_NAME, "title"))
        )
        assert "Products" in inventory_title.text

    else:
        # ❌ 실패 시 에러 메시지 확인
        error_msg = wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "h3[data-test='error']"))
        )
        assert "Epic sadface" in error_msg.text


