#!/usr/bin/env bash
# ============================================================
# THE LAST MILE — environment bootstrap (Agent 2)
#
# Installs the Blender 4.2 LTS portable Linux build into a tools
# directory (NOT into git). Idempotent: a second run reuses the
# existing install. Retries the download 5 times and checks the
# archive integrity before use.
#
# Usage:
#   scripts/utilities/setup_env.sh                 # install / reuse
#   scripts/utilities/setup_env.sh --print-path    # print blender path
#
# Environment variables (all optional):
#   LM_TOOLS_DIR        tools root           (default: $HOME/lm_tools)
#   LM_BLENDER_VERSION  version string       (default: 4.2.23)
#   LM_BLENDER_SHA256   expected sha256      (default: unset -> size + archive check only)
#   LM_SKIP_LIB_CHECK   set to 1 to skip the shared-library check
#
# Exit codes: 0 ok, non-zero on failure. Never prints a secret.
# ============================================================
set -euo pipefail

LM_BLENDER_VERSION="${LM_BLENDER_VERSION:-4.2.23}"
LM_TOOLS_DIR="${LM_TOOLS_DIR:-$HOME/lm_tools}"
BLENDER_DIR="$LM_TOOLS_DIR/blender-$LM_BLENDER_VERSION-linux-x64"
BLENDER_BIN="$BLENDER_DIR/blender"
ARCHIVE="$LM_TOOLS_DIR/blender-$LM_BLENDER_VERSION-linux-x64.tar.xz"
PRIMARY_URL="https://download.blender.org/release/Blender4.2/blender-$LM_BLENDER_VERSION-linux-x64.tar.xz"
FALLBACK_URL="https://mirror.clarkson.edu/blender/release/Blender4.2/blender-$LM_BLENDER_VERSION-linux-x64.tar.xz"
MIN_BYTES=300000000   # the 4.2.x build is about 350 MB

log() { printf '[setup_env] %s\n' "$*"; }
die() { printf '[setup_env] ERROR: %s\n' "$*" >&2; exit 1; }

# ---------------------------------------------------------------
# 0. Tool availability
# ---------------------------------------------------------------
command -v curl  >/dev/null 2>&1 || die "curl is required"
command -v tar   >/dev/null 2>&1 || die "tar is required"

if [ "${1:-}" = "--print-path" ]; then
  [ -x "$BLENDER_BIN" ] || die "Blender is not installed; run without --print-path first"
  printf '%s\n' "$BLENDER_BIN"
  exit 0
fi

# ---------------------------------------------------------------
# 1. Reuse an existing valid install (idempotent)
# ---------------------------------------------------------------
reuse=false
if [ -x "$BLENDER_BIN" ]; then
  if "$BLENDER_BIN" --version 2>/dev/null | head -n1 | grep -q "Blender $LM_BLENDER_VERSION"; then
    log "existing Blender $LM_BLENDER_VERSION found at $BLENDER_BIN — reuse"
    reuse=true
  else
    log "existing Blender at $BLENDER_BIN is not version $LM_BLENDER_VERSION — reinstalling"
    rm -rf "$BLENDER_DIR"
  fi
fi

# ---------------------------------------------------------------
# 2. Download (5 attempts, primary then fallback)
# ---------------------------------------------------------------
if [ "$reuse" = false ]; then
  mkdir -p "$LM_TOOLS_DIR"
  ok=false
  if [ -f "$ARCHIVE" ]; then
    size=$(stat -c %s "$ARCHIVE" 2>/dev/null || echo 0)
    if [ "$size" -ge "$MIN_BYTES" ] && tar -tJf "$ARCHIVE" >/dev/null 2>&1; then
      log "archive already present and readable ($size bytes) — reuse"
      ok=true
    else
      log "archive present but invalid ($size bytes) — re-download"
      rm -f "$ARCHIVE"
    fi
  fi

  attempt=1
  while [ "$ok" = false ] && [ "$attempt" -le 5 ]; do
    if [ $((attempt % 2)) -eq 1 ]; then url="$PRIMARY_URL"; else url="$FALLBACK_URL"; fi
    log "download attempt $attempt/5: $url"
    if curl -fSL --connect-timeout 20 --retry 2 --retry-delay 5 -o "$ARCHIVE.part" "$url"; then
      size=$(stat -c %s "$ARCHIVE.part" 2>/dev/null || echo 0)
      if [ "$size" -ge "$MIN_BYTES" ] && tar -tJf "$ARCHIVE.part" >/dev/null 2>&1; then
        mv "$ARCHIVE.part" "$ARCHIVE"
        log "download ok ($size bytes, archive readable)"
        ok=true
      else
        log "download unusable ($size bytes or corrupt archive)"
        rm -f "$ARCHIVE.part"
      fi
    else
      log "download failed"
      rm -f "$ARCHIVE.part"
    fi
    attempt=$((attempt + 1))
    [ "$ok" = false ] && sleep 5
  done
  [ "$ok" = true ] || die "could not download Blender $LM_BLENDER_VERSION after 5 attempts"

  # -------------------------------------------------------------
  # 3. Optional checksum
  # -------------------------------------------------------------
  if [ -n "${LM_BLENDER_SHA256:-}" ]; then
    actual=$(sha256sum "$ARCHIVE" | awk '{print $1}')
    if [ "$actual" != "$LM_BLENDER_SHA256" ]; then
      die "sha256 mismatch: expected $LM_BLENDER_SHA256, got $actual"
    fi
    log "sha256 verified"
  else
    log "sha256 not checked (LM_BLENDER_SHA256 not set); archive integrity was checked instead"
  fi

  # -------------------------------------------------------------
  # 4. Extract
  # -------------------------------------------------------------
  log "extracting to $LM_TOOLS_DIR"
  rm -rf "$BLENDER_DIR"
  tar -xf "$ARCHIVE" -C "$LM_TOOLS_DIR"
  [ -x "$BLENDER_BIN" ] || die "extraction did not produce $BLENDER_BIN"
fi

# ---------------------------------------------------------------
# 5. Shared libraries (Blender needs a few X/GL libraries even in
#    background mode). Install only the ones that are missing.
# ---------------------------------------------------------------
if [ "${LM_SKIP_LIB_CHECK:-0}" != "1" ]; then
  missing=$(ldd "$BLENDER_BIN" 2>/dev/null | awk '/not found/ {print $1}' | sort -u || true)
  if [ -n "$missing" ]; then
    log "missing shared libraries: $(echo "$missing" | tr '\n' ' ')"
    pkg_for() {
      case "$1" in
        libGL.so.1)          echo libgl1 ;;
        libEGL.so.1)         echo libegl1 ;;
        libICE.so.6)         echo libice6 ;;
        libSM.so.6)          echo libsm6 ;;
        libX11.so.6)         echo libx11-6 ;;
        libXext.so.6)        echo libxext6 ;;
        libXfixes.so.3)      echo libxfixes3 ;;
        libXi.so.6)          echo libxi6 ;;
        libXrender.so.1)     echo libxrender1 ;;
        libXxf86vm.so.1)     echo libxxf86vm1 ;;
        libxkbcommon.so.0)   echo libxkbcommon0 ;;
        libGLU.so.1)         echo libglu1-mesa ;;
        *)                   echo "" ;;
      esac
    }
    pkgs=""
    while IFS= read -r lib; do
      p=$(pkg_for "$lib")
      if [ -z "$p" ]; then
        die "no package mapping for missing library $lib (install it manually)"
      fi
      pkgs="$pkgs $p"
    done <<< "$missing"
    log "installing:$pkgs"
    if command -v apt-get >/dev/null 2>&1; then
      if [ "$(id -u)" = "0" ]; then
        apt-get update -qq && apt-get install -y --no-install-recommends $pkgs
      elif command -v sudo >/dev/null 2>&1 && sudo -n true 2>/dev/null; then
        sudo apt-get update -qq && sudo apt-get install -y --no-install-recommends $pkgs
      else
        die "missing libraries and no root/sudo to install them. Install manually:$pkgs"
      fi
    else
      die "no apt-get available and libraries are missing:$pkgs"
    fi
    still=$(ldd "$BLENDER_BIN" 2>/dev/null | awk '/not found/ {print $1}' | sort -u || true)
    [ -z "$still" ] || die "libraries still missing after install: $still"
    log "all shared libraries resolved"
  else
    log "all shared libraries present"
  fi
fi

# ---------------------------------------------------------------
# 6. Verify the executable
# ---------------------------------------------------------------
version_line=$("$BLENDER_BIN" --version 2>&1 | head -n1 || true)
case "$version_line" in
  *"Blender $LM_BLENDER_VERSION"*) log "verified: $version_line" ;;
  *) die "unexpected version output: '$version_line'" ;;
esac

"$BLENDER_BIN" -b --factory-startup --python-exit-code 1 \
  --python-expr "import bpy; print('BPY_OK', bpy.app.version_string)" 2>&1 | grep -q "BPY_OK" \
  || die "Blender background mode failed (no BPY_OK)"

# ---------------------------------------------------------------
# 7. Export the path for later steps
# ---------------------------------------------------------------
if [ -n "${GITHUB_ENV:-}" ]; then
  {
    echo "BLENDER_BIN=$BLENDER_BIN"
    echo "LM_BLENDER_VERSION=$LM_BLENDER_VERSION"
  } >> "$GITHUB_ENV"
fi
log "BLENDER_BIN=$BLENDER_BIN"
log "done"
