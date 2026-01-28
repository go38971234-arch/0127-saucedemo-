import pytest
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException

BASE_URL = "https://www.saucedemo.com/"

def get_bad():
    options = Options()
    options.add_argument("--incognito")
    return options

@pytest.fixture
def driver():
    chrome_options = get_bad()
    driver = webdriver.Chrome(options=chrome_options)
    driver.get(BASE_URL)
    yield driver
    driver.quit()

def test_add_to_cart(driver):
    wait = WebDriverWait(driver,10)
    # chrome_options = get_bad()
    # driver = webdriver.Chrome(options=chrome_options)

    #일단 로그인 부터
    wait.until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys("standard_user")

    # 비밀번호 입력
    wait.until(EC.visibility_of_element_located((By.ID, "password"))).send_keys("secret_sauce")

    # 로그인 버튼 클릭
    wait.until(EC.element_to_be_clickable((By.ID, "login-button"))).click()

    inventory_title = wait.until(
            EC.visibility_of_element_located((By.CLASS_NAME, "title"))
        )
    assert 'Products' in inventory_title.text

    time.sleep(1)

    # 상품 장바구니 담기
    wait.until(EC.element_to_be_clickable((By.ID,"add-to-cart-sauce-labs-backpack"))).click()
    # remove라고 뜨는지 확인
    remove_btn = wait.until(EC.visibility_of_element_located(
        (By.ID,"remove-sauce-labs-backpack")
    ))
    assert remove_btn.is_displayed()
    print("\nremove 버튼 확인")
    time.sleep(2)

    wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "[data-test='inventory-item-name']"))).click()
    time.sleep(2)
    
    detail_page_remove_btn = wait.until(EC.visibility_of_element_located(
        (By.ID,"remove")
    ))
    assert detail_page_remove_btn.is_displayed()
    print("상세 페이지에도 remove 버튼 있는 것 확인")

def test_remove(driver):
    wait = WebDriverWait(driver,10)
    #일단 로그인 부터
    wait.until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys("standard_user")

    # 비밀번호 입력
    wait.until(EC.visibility_of_element_located((By.ID, "password"))).send_keys("secret_sauce")

    # 로그인 버튼 클릭
    wait.until(EC.element_to_be_clickable((By.ID, "login-button"))).click()

    inventory_title = wait.until(
            EC.visibility_of_element_located((By.CLASS_NAME, "title"))
        )
    assert 'Products' in inventory_title.text
    time.sleep(1)

    # 상품 장바구니 2개 담기
    wait.until(EC.element_to_be_clickable((By.ID,"add-to-cart-sauce-labs-backpack"))).click()
    print("\n ✅백팩 장바구니에 담기 성공!")
    wait.until(EC.element_to_be_clickable((By.ID,"add-to-cart-sauce-labs-bike-light"))).click()
    print("\n ✅자전거 라이트 장바구니에 담기 성공!")
    time.sleep(1)
    #장바구니 ui 2개 담겨있는 지 확인
    cart_badge = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "shopping_cart_badge")))
    assert cart_badge.text == "2"
    print("\n ✅카트 뱃찌 2개 확인 완료")

    #장바구니 페이지 클릭
    wait.until(EC.element_to_be_clickable((By.CLASS_NAME,"shopping_cart_link"))).click()
    time.sleep(1)
    #각 상품 remove 버튼 클릭 
    wait.until(EC.element_to_be_clickable((By.ID,"remove-sauce-labs-backpack"))).click()
    print("\n ✅백팩 장바구니에서 삭제 완료!")
    wait.until(EC.element_to_be_clickable((By.ID,"remove-sauce-labs-bike-light"))).click()
    print("\n ✅자전거 라이트 장바구니에서 삭제 완료!")
    time.sleep(2)
    try:
        WebDriverWait(driver,5).until(EC.presence_of_element_located((By.CLASS_NAME, "shopping_cart_badge")))
        assert False, "❌ 장바구니가 비었는데 뱃지가 아직 존재함"
    except TimeoutException:
        assert True  # 요소 못 찾았다는 뜻 = 정상
        print("\n ✅장바구니 비어있음!👌")




