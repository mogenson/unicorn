include("$(PORT_DIR)/boards/manifest.py")

# micropython-lib deps
require("bundle-networking")
require("aiohttp")

# stub typing annotations on device
freeze("$(MPY_DIR)/../.micropython/lib", "typing.py")

# freeze pimoroni modules
freeze("$(MPY_DIR)/../pimoroni-pico/micropython/modules_py", "pimoroni.py")
freeze("$(MPY_DIR)/../pimoroni-pico/micropython/modules_py", "boot.py")
freeze("$(MPY_DIR)/../../modules/wireless", "ezwifi.py")

# main application
freeze("$(MPY_DIR)/../../bus_sign")
