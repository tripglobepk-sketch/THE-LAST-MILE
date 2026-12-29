#!/usr/bin/env bash
# ============================================================
# THE LAST MILE — fetch the verified login-free assets (T-013)
#
# Downloads only URLs that were checked in Mission 1 and need no account.
# Nothing here logs in or bypasses a paywall.
#
# Poly Haven models are fetched through the public files API so that the
# model's texture maps come with the .blend. A Poly Haven .blend does NOT
# contain its textures; without the maps the materials render magenta.
# This was measured in Mission 1 (docs/asset_research/AGENT2_ASSET_CANDIDATES.md §2.2).
#
# Usage:
#   scripts/asset_validation/fetch_free_assets.sh                 # all assets
#   scripts/asset_validation/fetch_free_assets.sh --list          # show the manifest
#   scripts/asset_validation/fetch_free_assets.sh --only A,B      # some assets
#   scripts/asset_validation/fetch_free_assets.sh --dest DIR      # target folder
#   scripts/asset_validation/fetch_free_assets.sh --verify-only   # re-check files
#
# Output: $DEST/<ASSET_ID>/... and $DEST/SHA256SUMS
# Exit code: 0 only when every requested asset is present and matches.
# ============================================================
set -euo pipefail

DEST="build/assets"
ONLY=""
VERIFY_ONLY=0
LIST_ONLY=0
API="https://api.polyhaven.com"

usage() {
    sed -n '2,26p' "$0" | sed 's/^# \{0,1\}//'
}

# id | kind | source | bytes | sha256
# kind: ph-model  -> source is the Poly Haven asset slug (.blend 2K + texture maps)
#       ph-tex    -> Poly Haven texture set at 2K JPG (diff, nor_gl, rough);
#                    use --dest assets/textures so the kit finds them
#       url       -> source is a direct file URL; bytes and sha256 are optional ("-" = not fixed)
MANIFEST=$(cat <<'EOF'
ENV_TREE_FIR_SAPLING_01|ph-model|fir_sapling|-|-
TEX_ASPHALT_02|ph-tex|asphalt_02|-|-
TEX_CONCRETE_WALL_04|ph-tex|concrete_wall_004|-|-
TEX_ROCK_FACE_03|ph-tex|rock_face_03|-|-
ENV_ROCK_BOULDER_01|ph-model|boulder_01|-|-
HDRI_NIGHT_FOREST_01|url|https://dl.polyhaven.org/file/ph-assets/HDRIs/hdr/2k/kloppenheim_07_2k.hdr|6651450|04eae86b996143caafef09e9fa07bd1463d35b8a93289a101ed7714ad7035ddb
AUD_RAIN_AMBIENCE_01|url|https://opengameart.org/sites/default/files/amb_rain_loop_1.ogg|1593741|ae578791d46218d180a0e3aebefb5d621dbdd3f1627899c25210379f57d480b0
CHAR_WANDERER_01|url|https://grab3d.com/dl/stylized-zombie-rigged/stylized-zombie-rigged.glb|14155080|-
EOF
)

TMP=""
cleanup() { [ -n "$TMP" ] && rm -rf "$TMP"; }
trap cleanup EXIT

fail() { echo "FETCH_FAILED $*" >&2; exit 1; }

while [ $# -gt 0 ]; do
    case "$1" in
        --dest)        DEST="${2:?--dest needs a path}"; shift 2 ;;
        --only)        ONLY="${2:?--only needs an ID list}"; shift 2 ;;
        --verify-only) VERIFY_ONLY=1; shift ;;
        --list)        LIST_ONLY=1; shift ;;
        -h|--help)     usage; exit 0 ;;
        *)             fail "unknown argument: $1" ;;
    esac
done

TMP=$(mktemp -d)

wanted() {
    [ -z "$ONLY" ] && return 0
    case ",$ONLY," in
        *",$1,"*) return 0 ;;
        *) return 1 ;;
    esac
}

if [ "$LIST_ONLY" -eq 1 ]; then
    printf '%-24s %-9s %s\n' "ASSET" "KIND" "SOURCE"
    printf '%s\n' "$MANIFEST" | while IFS='|' read -r id kind source _bytes _sha; do
        printf '%-24s %-9s %s\n' "$id" "$kind" "$source"
    done
    exit 0
fi

command -v curl >/dev/null || fail "curl is not installed"
command -v python3 >/dev/null || fail "python3 is not installed"

# Download one URL to one path, with a size floor and an HTML-page guard.
download() {
    local url="$1" out="$2" expect="${3:--}" label="$4"
    mkdir -p "$(dirname "$out")"
    echo "FETCH_START $label $url"
    curl -fsSL --retry 3 --retry-delay 2 --connect-timeout 20 --max-time 600 \
        -o "$out.part" "$url" || fail "download error for $label ($url)"
    local bytes
    bytes=$(stat -c %s "$out.part")
    [ "$bytes" -gt 1024 ] || { rm -f "$out.part"; fail "$label is only $bytes bytes"; }
    if head -c 400 "$out.part" | grep -qi '<html'; then
        rm -f "$out.part"
        fail "$label returned an HTML page, not a file"
    fi
    if [ "$expect" != "-" ] && [ "$bytes" != "$expect" ]; then
        rm -f "$out.part"
        fail "$label is $bytes bytes, expected $expect"
    fi
    mv "$out.part" "$out"
    echo "FETCH_OK $label $bytes bytes"
}

# Verify a stored file: optional fixed size and optional sha256.
verify_file() {
    local path="$1" expect="$2" sha="$3" label="$4"
    [ -f "$path" ] || fail "$label is missing ($path)"
    local bytes
    bytes=$(stat -c %s "$path")
    [ "$bytes" -gt 1024 ] || fail "$label is only $bytes bytes"
    if [ "$expect" != "-" ] && [ "$bytes" != "$expect" ]; then
        fail "$label is $bytes bytes, expected $expect"
    fi
    if [ "$sha" != "-" ] && [ -n "$sha" ]; then
        local got
        got=$(sha256sum "$path" | cut -d' ' -f1)
        [ "$got" = "$sha" ] || fail "$label sha256 $got, expected $sha"
    fi
    echo "VERIFY_OK $label $bytes bytes"
}

# Resolve a Poly Haven .blend at one resolution plus its texture includes.
ph_model_urls() {
    local slug="$1" api_json="$TMP/$slug.api.json"
    curl -fsSL --retry 3 --connect-timeout 20 --max-time 120 \
        -o "$api_json" "$API/files/$slug" || fail "Poly Haven API error for $slug"
    python3 - "$api_json" "$slug" <<'PY'
import json, sys

api = json.load(open(sys.argv[1], encoding="utf-8"))
slug = sys.argv[2]
try:
    res = api["blend"]["2k"]["blend"]
except KeyError:
    sys.exit("no 2K .blend entry for %s" % slug)
print("blend\t%s\t%s" % (res["url"], res["size"]))
for rel, info in sorted(res.get("include", {}).items()):
    print("%s\t%s\t%s" % (rel, info["url"], info["size"]))
PY
}

fetch_ph_model() {
    local id="$1" slug="$2" dir="$DEST/$1" rel url size out
    ph_model_urls "$slug" > "$TMP/$slug.urls"
    [ -s "$TMP/$slug.urls" ] || fail "no files listed for $slug"
    while IFS=$'\t' read -r rel url size; do
        [ -n "$rel" ] || continue
        if [ "$rel" = "blend" ]; then
            out="$dir/${slug}_2k.blend"
        else
            out="$dir/$rel"
        fi
        if [ "$VERIFY_ONLY" -eq 1 ]; then
            verify_file "$out" "$size" "-" "$id/$(basename "$out")"
        else
            download "$url" "$out" "$size" "$id/$(basename "$out")"
        fi
    done < "$TMP/$slug.urls"
    # The .blend references textures/ next to itself; the include paths already
    # place them there, so a correct fetch means no missing external files.
    [ -f "$dir/${slug}_2k.blend" ] || fail "$id has no .blend"
}

# Resolve a Poly Haven texture set (2K JPG: diff, nor_gl, rough) and its file list.
ph_tex_urls() {
    local slug="$1" api_json="$TMP/$slug.api.json"
    curl -fsSL --retry 3 --connect-timeout 20 --max-time 120 \
        -o "$api_json" "$API/files/$slug" || fail "Poly Haven API error for $slug"
    python3 - "$api_json" "$slug" <<'PY'
import json, sys

api = json.load(open(sys.argv[1], encoding="utf-8"))
slug = sys.argv[2]
for key, name in (("Diffuse", "diff"), ("nor_gl", "nor_gl"), ("Rough", "rough")):
    try:
        res = api[key]["2k"]["jpg"]
    except KeyError:
        sys.exit("missing %s 2K jpg for %s" % (key, slug))
    print("%s_%s_2k.jpg\t%s\t%s" % (slug, name, res["url"], res["size"]))
PY
}

fetch_ph_tex() {
    local id="$1" slug="$2" dir="$DEST/$1" fname url size out
    ph_tex_urls "$slug" > "$TMP/$slug.texurls"
    [ -s "$TMP/$slug.texurls" ] || fail "no texture maps listed for $slug"
    while IFS=$'\t' read -r fname url size; do
        [ -n "$fname" ] || continue
        out="$dir/$fname"
        if [ "$VERIFY_ONLY" -eq 1 ]; then
            verify_file "$out" "$size" "-" "$id/$fname"
        else
            download "$url" "$out" "$size" "$id/$fname"
        fi
    done < "$TMP/$slug.texurls"
}

count=0
printf '%s\n' "$MANIFEST" | while IFS='|' read -r id kind source bytes sha; do
    [ -n "$id" ] || continue
    wanted "$id" || continue
    count=$((count + 1))
    case "$kind" in
        ph-model) fetch_ph_model "$id" "$source" ;;
        ph-tex) fetch_ph_tex "$id" "$source" ;;
        url)
            name=$(basename "${source%%\?*}")
            if [ "$VERIFY_ONLY" -eq 1 ]; then
                verify_file "$DEST/$id/$name" "$bytes" "$sha" "$id/$name"
            else
                download "$source" "$DEST/$id/$name" "$bytes" "$id/$name"
            fi
            ;;
        *) fail "unknown asset kind: $kind" ;;
    esac
done

if [ "$VERIFY_ONLY" -eq 0 ]; then
    ( cd "$DEST" && find . -type f ! -name SHA256SUMS ! -name '*.part' -print0 \
        | sort -z | xargs -0 -r sha256sum ) > "$DEST/SHA256SUMS"
    echo "FETCH_SUMS $DEST/SHA256SUMS"
fi

files=$(cd "$DEST" && find . -type f ! -name SHA256SUMS -print | wc -l)
bytes=$(cd "$DEST" && find . -type f ! -name SHA256SUMS -print0 | xargs -0 -r stat -c %s | awk '{s+=$1} END {print s+0}')
echo "FETCH_FREE_ASSETS_OK files=$files bytes=$bytes dest=$DEST"
