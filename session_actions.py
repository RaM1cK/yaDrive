import subprocess
import time

import psutil

from appium import webdriver
from appium.webdriver.webdriver import WebDriver
from appium.options.android import UiAutomator2Options

from selenium.common.exceptions import WebDriverException, InvalidSessionIdException


class Driver:
    def __init__(self, url: str, capabilities: dict) -> None:
        self.url = url
        self.capabilities = capabilities
        self.appium_process_id = None
        self.emulator_process_id = None
        self.driver = None

    def __call__(self) -> WebDriver:
        if not self.driver:
            self.driver = self.wait_for_emulator()
        else:
            try:
                _ = self.driver.current_context
            except InvalidSessionIdException:
                self.driver = self.start_session()

        return self.driver

    def wait_for_emulator(self) -> WebDriver:
        while True:
            adb_process = subprocess.Popen(
                ['adb', '-s', 'emulator-5554', 'shell', 'getprop', 'sys.boot_completed'],
                shell=True,
                text=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT
            )

            res = adb_process.stdout.read().strip()

            if res == '1':
                while True:
                    try:
                        return self.start_session()
                    except WebDriverException:
                        time.sleep(1)
                        continue
            elif 'not found' in res:
                self.appium_process_id = subprocess.Popen(
                    'appium',
                    shell=True,
                    stdout=subprocess.DEVNULL
                ).pid

                self.emulator_process_id = subprocess.Popen(
                    ['emulator', '-avd', 'Medium_Phone'],
                    shell=True,
                    stdout=subprocess.DEVNULL
                ).pid

            time.sleep(5)

    def start_session(self) -> WebDriver:
        return webdriver.Remote(self.url, options=UiAutomator2Options().load_capabilities(self.capabilities))

    @staticmethod
    def kill_process(process_id: int):
        parent = psutil.Process(process_id)
        for child in parent.children(recursive=True):
            child.kill()
        parent.kill()

    def __del__(self):
        if not self.driver:
            self.driver.quit()

        self.kill_process(self.emulator_process_id)
        self.kill_process(self.appium_process_id)
