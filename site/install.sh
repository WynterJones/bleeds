#!/bin/sh
# Bleeds installer — https://bleeds.wynter.ai/install.sh
# Usage:
#   curl -fsSL https://bleeds.wynter.ai/install.sh | sh
#   curl -fsSL https://bleeds.wynter.ai/install.sh | sh -s -- --as-bd
set -eu

VERSION="0.2.0"
BASE_URL="https://dl.wynter.ai/bleeds"
INSTALL_DIR="${BLEEDS_INSTALL_DIR:-$HOME/.local/bin}"
AS_BD=0

for arg in "$@"; do
  case "$arg" in
    --as-bd) AS_BD=1 ;;
    -h|--help)
      echo "Usage: install.sh [--as-bd]"
      echo "  --as-bd   Also link \$HOME/.local/bin/bd -> bleeds (backs up existing bd to bd-dolt)"
      exit 0
      ;;
    *)
      echo "bleeds install: unknown option: $arg" >&2
      exit 1
      ;;
  esac
done

OS="$(uname -s)"
ARCH="$(uname -m)"

if [ "$OS" != "Darwin" ] || [ "$ARCH" != "arm64" ]; then
  echo "Prebuilt binary is currently macOS Apple Silicon (Darwin arm64); detected $OS $ARCH." >&2
  echo "Build from source with Blood (https://github.com/anomalyco/blood):" >&2
  echo "  git clone https://github.com/WynterJones/bleeds.git && cd bleeds && blood build -o ./bleeds" >&2
  exit 1
fi

ARCHIVE="bleeds-${VERSION}-macos-arm64.tar.gz"
TMP_DIR="$(mktemp -d "${TMPDIR:-/tmp}/bleeds-install.XXXXXX")"
cleanup() { rm -rf "$TMP_DIR"; }
trap cleanup EXIT

echo "Downloading Bleeds v${VERSION} (${OS} ${ARCH})..."
curl -fsSL "${BASE_URL}/${ARCHIVE}" -o "${TMP_DIR}/${ARCHIVE}"
curl -fsSL "${BASE_URL}/SHA256SUMS.txt" -o "${TMP_DIR}/SHA256SUMS.txt"

(
  cd "$TMP_DIR"
  grep "  ${ARCHIVE}\$" SHA256SUMS.txt > expected.sha256
  if command -v shasum >/dev/null 2>&1; then
    shasum -a 256 -c expected.sha256
  else
    sha256sum -c expected.sha256
  fi
)

tar -xzf "${TMP_DIR}/${ARCHIVE}" -C "${TMP_DIR}"
mkdir -p "$INSTALL_DIR"
install -m 755 "${TMP_DIR}/bleeds" "${INSTALL_DIR}/bleeds"
echo "Installed ${INSTALL_DIR}/bleeds"

if [ "$AS_BD" -eq 1 ]; then
  BD_PATH="${INSTALL_DIR}/bd"
  if [ -e "$BD_PATH" ] || [ -L "$BD_PATH" ]; then
    CUR_TARGET="$(readlink "$BD_PATH" 2>/dev/null || true)"
    if [ "$CUR_TARGET" != "${INSTALL_DIR}/bleeds" ] && [ ! -e "${INSTALL_DIR}/bd-dolt" ] && [ ! -L "${INSTALL_DIR}/bd-dolt" ]; then
      mv "$BD_PATH" "${INSTALL_DIR}/bd-dolt"
      echo "Backed up previous bd to ${INSTALL_DIR}/bd-dolt"
    fi
  fi
  ln -sf "${INSTALL_DIR}/bleeds" "$BD_PATH"
  echo "Linked ${BD_PATH} -> ${INSTALL_DIR}/bleeds"
fi

"${INSTALL_DIR}/bleeds" --version
case ":${PATH}:" in
  *":${INSTALL_DIR}:"*) ;;
  *)
    echo "Add ${INSTALL_DIR} to your PATH:"
    echo "  export PATH=\"${INSTALL_DIR}:\$PATH\""
    ;;
esac
