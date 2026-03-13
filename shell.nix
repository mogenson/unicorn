{
  pkgs ? import (fetchTarball {
    url = "https://github.com/NixOS/nixpkgs/archive/nixos-25.11.tar.gz";
    sha256 = "0ax8m8l20zd6hrbylrvlgs1inzd4nld8x4kh7r8k11inz7nfdjmw";
  }) { },
}:

pkgs.mkShell {
  packages = with pkgs; [
    ccache
    cmake
    gcc-arm-embedded-13 # arm-none-eabi-gcc 13.3.Rel1 (matches CI)
    git
    gnumake
    micropython
    python3
  ];

  shellHook = ''
    export CI_USE_ENV=1
    export CI_PROJECT_ROOT="$(pwd)"
    export CI_BUILD_ROOT="$(pwd)/build"
    MPY_LIB="$CI_BUILD_ROOT/.micropython/lib"
    mkdir -p "$CI_BUILD_ROOT"

    # Create a venv so pip installs from ci/micropython.sh work
    mkdir -p "$MPY_LIB"
    if [ ! -d "$CI_BUILD_ROOT/.venv" ]; then
      python3 -m venv "$CI_BUILD_ROOT/.venv"
    fi
    source "$CI_BUILD_ROOT/.venv/bin/activate"
    pip install -q aiohttp 2>/dev/null
    micropython -m mip install --target "$MPY_LIB" aiohttp
    micropython -m mip install --target "$MPY_LIB" github:josverl/micropython-stubs/mip/typing.json
    source ci/micropython.sh

    # Let python3 and micropython find mock modules, bus-sign app, and shared modules
    export PYTHONPATH="$CI_PROJECT_ROOT/mocks:$CI_PROJECT_ROOT/bus_sign:$CI_PROJECT_ROOT/modules/wireless"
    export MICROPYPATH=".frozen:$MPY_LIB:$CI_PROJECT_ROOT/mocks:$CI_PROJECT_ROOT/bus_sign:$CI_PROJECT_ROOT/modules/wireless"

    if [ ! -d "$CI_BUILD_ROOT/micropython" ]; then
      ci_prepare_all
    fi

    echo ""
    echo "Unicorn MicroPython build environment"
    echo "  arm-none-eabi-gcc: $(arm-none-eabi-gcc --version | head -1)"
    echo "  cmake:             $(cmake --version | head -1)"
    echo "  python3:           $(python3 --version)"
    echo "  venv:              $CI_BUILD_ROOT/.venv"
    echo ""
    echo "To build pico_w_galactic:"
    echo "  ci_cmake_configure pico_w_galactic"
    echo "  ci_cmake_build pico_w_galactic"
    echo ""
    echo "Output: build/pico_w_galactic.uf2"
    echo ""
  '';
}
