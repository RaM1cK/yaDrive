import time

from time import sleep
from appium.webdriver.common.appiumby import AppiumBy
from appium.webdriver import WebElement

from selenium.webdriver import ActionChains
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.actions import interaction
from selenium.webdriver.common.actions.action_builder import ActionBuilder

import constants
from session_actions import Driver

from contour_detection import finding_cars_on_screen

scroll_bar_is_flicked: bool = False
scroll_bar: WebElement | None = None

driver: Driver | None = None


# def main(url: str = constants.appium_server_url, capabilities: dict = constants.Capabilities) -> None:
#     global driver
#
#     while (command := input('~/: ')) != 'terminate':
#         if command == 'start':
#             driver = Driver(url, capabilities)

def main(url: str = constants.appium_server_url, capabilities: dict = constants.Capabilities) -> None:
    global driver

    try:
        driver = Driver(url=url, capabilities=capabilities)
        set_location(51.561903, 45.974037)

        flick_scroll_bar_down()

        get_to_location()

        finding_cars()

        time.sleep(2)
    finally:
        del driver


def set_location(latitude: float, longitude: float) -> None:
    driver().set_location(latitude, longitude)

    time.sleep(5)


def finding_cars() -> list[tuple[int, int]]:
    print('Finding cars...')

    while not (screen_car_coordinates := finding_cars_on_screen(driver().get_screenshot_as_base64())):
        zoom_screen()

    return screen_car_coordinates


def close_etc() -> None:
    pos = (990, 180)

    driver().tap([pos])


def zoom_screen() -> None:
    actions = ActionChains(driver())

    finger1 = actions.w3c_actions.add_pointer_input(interaction.POINTER_TOUCH, "finger1")
    finger2 = actions.w3c_actions.add_pointer_input(interaction.POINTER_TOUCH, "finger2")

    finger1.create_pointer_move(duration=0, x=540, y=600)
    finger1.create_pointer_down()
    finger1.create_pointer_move(x=540, y=700)
    finger1.create_pointer_up(0)

    finger2.create_pointer_move(duration=0, x=540, y=1400)
    finger2.create_pointer_down()
    finger2.create_pointer_move(x=540, y=1300)
    finger2.create_pointer_up(0)

    actions.w3c_actions.devices = [finger1, finger2]
    actions.perform()

    sleep(0.2)


def flick_scroll_bar_down() -> None:
    global scroll_bar_is_flicked
    global scroll_bar

    try:
        scroll_bar = driver().find_element(by=AppiumBy.XPATH, value='//android.widget.ScrollView')
    except NoSuchElementException:
        close_etc()

    if not scroll_bar_is_flicked:
        actions = ActionBuilder(driver())

        (actions.pointer_action
         .move_to_location(x=540, y=2100)
         .pointer_down()
         .move_to_location(x=540, y=2300)
         .pointer_up(0))

        actions.perform()

    scroll_bar_is_flicked = True


def get_to_location() -> None:
    pos = (991, 1954)

    driver().tap([pos])

    time.sleep(1)
