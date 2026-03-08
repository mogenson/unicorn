{ pkgs ? import <nixpkgs> {} }:

pkgs.mkShell {
  packages = with pkgs; [
    gcc-arm-embedded-13  # arm-none-eabi-gcc 13.3.Rel1 (matches CI)
    cmake
    gnumake
    ccache
    git
    python3
  ];

  shellHook = ''
    export CI_USE_ENV=1
    export CI_PROJECT_ROOT="$(pwd)"
    export CI_BUILD_ROOT="$(pwd)/build"
    mkdir -p "$CI_BUILD_ROOT"

    # Create a venv so pip installs from ci/micropython.sh work
    if [ ! -d "$CI_BUILD_ROOT/.venv" ]; then
      python3 -m venv "$CI_BUILD_ROOT/.venv"
    fi
    source "$CI_BUILD_ROOT/.venv/bin/activate"
    source ci/micropython.sh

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
