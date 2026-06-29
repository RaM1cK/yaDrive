appium_server_url: str = 'http://localhost:4723'
Capabilities = dict(
    platformName='Android',
    automationName='uiautomator2',
    deviceName='Android',
    appPackage='com.yandex.mobile.drive',
    appActivity='com.yandex.mobile.drive.Container',
    noReset=True,
    language='en',
    locale='US',
    newCommandTimeout=60
)

default_location: tuple[float, float] = (51.561903, 45.974037)
