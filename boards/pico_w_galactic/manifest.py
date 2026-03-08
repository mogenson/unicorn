include("$(PORT_DIR)/boards/manifest.py")

require("aioble")
require("aiohttp")
require("bundle-networking")
require("sdcard")
require("urllib.urequest")

freeze("$(MPY_DIR)/../pimoroni-pico/micropython/modules_py", "pimoroni.py")
freeze("$(MPY_DIR)/../pimoroni-pico/micropython/modules_py", "boot.py")

freeze("../../modules/wireless")

# main application
freeze("../../bus-sign")
