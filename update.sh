#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

version=1.14.11
case "$(uname -sm)" in
    "Linux x86_64") arch=amd64; digest=4ee312005becc6cdb9315508f42238d2908eac62cde895d2000aa278ec7feeec ;;
    "Linux aarch64") arch=arm64; digest=ec4d676f4f92b6f75065eb9b8e5ea9a3f4181d0624ba1517b5bebd4409bf4182 ;;
    *) echo "Requires Linux amd64 or arm64" >&2; exit 1 ;;
esac

base="sing-box-$version-linux-$arch"
archive="$base.tar.gz"
tmp=$(mktemp -d ./.install-XXXXXX)
trap 'rm -rf "$tmp"' EXIT
verify() {
    echo "$digest  $1" | sha256sum --check --status
}
if ! verify "$archive" 2>/dev/null; then
    curl -fsSL --retry 3 --connect-timeout 10 --max-time 180 \
        "https://github.com/SagerNet/sing-box/releases/download/v$version/$archive" -o "$tmp/$archive"
    verify "$tmp/$archive"
    mv "$tmp/$archive" "$archive"
fi
tar -xzf "$archive" -C "$tmp" "$base/sing-box"
mv -f "$tmp/$base/sing-box" ./sing-box
python3 build.py
