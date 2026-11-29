#!/usr/bin/env bash
# Packages skua-tools for Linux or macOS as skua-tools-<version>-<target>.tar.gz, with
# <tarball>.sha256 next to it. Builds the release binaries for <target> first.
#
# Contents (under skua-tools-<version>-<target>/):
#   bin/              every binary, plus the names that pick a mode as symbolic links
#                     (gunzip, zcat -> gzip; unix2dos -> dos2unix), as Skua Bash's links
#   LICENSE           skua-tools (MIT)
#   THIRD-PARTY.txt   the license of every crate compiled in (cargo-about, tools/about.toml for
#                     <target>, tools/third-party-unix.hbs)
#   SHA256SUMS        sha256 of every other regular file (sha256sum -c format)
#
# Usage: tools/package-unix.sh --target <triple> --out <dir> [--version <v>]
set -euo pipefail

repo="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
target='' out='' version='dev'
while [[ $# -gt 0 ]]; do
    case "$1" in
        --target) target="$2"; shift 2 ;;
        --out) out="$2"; shift 2 ;;
        --version) version="$2"; shift 2 ;;
        *) echo "package-unix.sh: unknown argument: $1" >&2; exit 2 ;;
    esac
done
if [[ -z "$target" || -z "$out" ]]; then
    echo "usage: package-unix.sh --target <triple> --out <dir> [--version <v>]" >&2
    exit 2
fi
case "$target" in
    *-linux-*|*-apple-darwin) ;;
    *) echo "package-unix.sh: not a Linux or macOS target: $target" >&2; exit 2 ;;
esac

sha256() {
    if command -v sha256sum >/dev/null; then sha256sum "$@"; else shasum -a 256 "$@"; fi
}

cargo build --release --locked --target "$target" --bins --manifest-path "$repo/Cargo.toml"
release="$repo/target/$target/release"
bins="$(cargo metadata --format-version 1 --no-deps --manifest-path "$repo/Cargo.toml" |
    python3 -c 'import json,sys; print(" ".join(t["name"] for p in json.load(sys.stdin)["packages"] for t in p["targets"] if "bin" in t["kind"]))')"

name="skua-tools-$version-$target"
mkdir -p "$out"
out="$(cd "$out" && pwd)"
stage="$out/$name"
rm -rf "$stage" "$out/$name.tar.gz" "$out/$name.tar.gz.sha256"
mkdir -p "$stage/bin"

for b in $bins; do
    cp "$release/$b" "$stage/bin/$b"
    chmod 755 "$stage/bin/$b"
done
ln -s gzip "$stage/bin/gunzip"
ln -s gzip "$stage/bin/zcat"
ln -s dos2unix "$stage/bin/unix2dos"
cp "$repo/LICENSE" "$stage/LICENSE"

config="$(mktemp)"
trap 'rm -f "$config"' EXIT
sed "s/^targets = .*/targets = [\"$target\"]/" "$repo/tools/about.toml" > "$config"
cargo about generate --fail --locked -c "$config" -m "$repo/Cargo.toml" \
    -o "$stage/THIRD-PARTY.txt" "$repo/tools/third-party-unix.hbs"

(cd "$stage" && find . -type f ! -name SHA256SUMS | sed 's|^\./||' | LC_ALL=C sort |
    while read -r f; do sha256 "$f"; done > SHA256SUMS)
tar -C "$out" -czf "$out/$name.tar.gz" "$name"
(cd "$out" && sha256 "$name.tar.gz" > "$name.tar.gz.sha256")
echo "bundle   $stage"
echo "tarball  $out/$name.tar.gz ($(wc -c < "$out/$name.tar.gz" | tr -d ' ') bytes)"
echo "sha256   $(cut -d' ' -f1 "$out/$name.tar.gz.sha256")"
