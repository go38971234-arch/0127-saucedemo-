from pom.login_page import LoginPage
from pom.inventory_page import InventoryPage
from pom.cart_page import CartPage

def test_remove_items(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    cart_page = CartPage(driver)

    # 로그인
    login_page.login("standard_user", "secret_sauce")

    # 인벤토리 페이지 확인
    inventory_page.verify_loaded()

    # 상품 2개 담기
    inventory_page.add_backpack()
    inventory_page.add_bike_light()

    # 카트 뱃지 2 확인
    assert inventory_page.get_cart_count() == "2"

    # 장바구니 페이지 이동
    inventory_page.open_cart()

    # 상품 제거
    cart_page.remove_backpack()
    cart_page.remove_bike_light()

    # 장바구니 비었는지 확인
    assert cart_page.is_cart_empty()
