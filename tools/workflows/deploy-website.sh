#!/usr/bin/env bash
#
# deploy-website.sh -- server-side staging deploy for the FreeCAD website.
#
# Fetches the pinned branch, rebuilds the Hugo site into a temporary
# directory, and swaps it into place only after a successful build.
# Runs on the Incus staging container as a dedicated unprivileged account.
#
# The deployed branch is hard-coded on purpose -- it is never taken from a
# caller argument.

set -euo pipefail

REMOTE="origin"
BRANCH="main"
REMOTE_REF="${REMOTE}/${BRANCH}"

REPO_DIR="${DEPLOY_REPO_DIR:-/var/www/Website}"
PUBLIC_DIR="${REPO_DIR}/public"
LOCK_FILE="${DEPLOY_LOCK_FILE:-/tmp/freecad-website.lock}"
HUGO_BIN="${HUGO_BIN:-hugo}"
HUGO_ENVIRONMENT="${HUGO_ENVIRONMENT:-production}"
BASE_URL="${DEPLOY_BASE_URL:?DEPLOY_BASE_URL must be set to the base URL of the site when called by the deployment run script}"

# The PDF and EPUB manuals, from the latest published release (manual.yaml).
MANUAL_URL="https://github.com/FreeCAD/Website/releases/latest/download"
MANUAL_DIR="${REPO_DIR}/.cache/manual"

BUILD_DIR=""
OLD_PUBLIC=""
MANUAL_NEW=""

log() {
    printf '%s deploy-website: %s\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$*"
}

cleanup() {
    [ -n "$BUILD_DIR" ] && rm -rf "$BUILD_DIR"
    [ -n "$OLD_PUBLIC" ] && rm -rf "$OLD_PUBLIC"
    [ -n "$MANUAL_NEW" ] && rm -rf "$MANUAL_NEW"
    return 0
}
trap cleanup EXIT

fetch() {
    curl --fail --silent --show-error --location --retry 2 --max-time 120 --output "$2" "$1"
}

# Replaces MANUAL_DIR if the release's checksums differ from the ones there.
# Any failure leaves it as it was. Called from a condition, where "set -e"
# has no effect, so each step returns on its own.
update_manual() {
    local name
    mkdir -p "$(dirname "$MANUAL_DIR")" || return 1
    MANUAL_NEW="$(mktemp -d "${MANUAL_DIR}.XXXXXX")" || return 1
    fetch "${MANUAL_URL}/SHA256SUMS" "${MANUAL_NEW}/SHA256SUMS" || return 1
    if cmp -s "${MANUAL_NEW}/SHA256SUMS" "${MANUAL_DIR}/SHA256SUMS"; then
        return 0
    fi
    if [ ! -s "${MANUAL_NEW}/SHA256SUMS" ] ||
        grep -qvE '^[0-9a-f]{64}  a-freecad-manual(_[a-z]{2})?\.(pdf|epub)$' "${MANUAL_NEW}/SHA256SUMS"; then
        log "unexpected file names in the manual's SHA256SUMS"
        return 1
    fi
    while read -r _ name; do
        fetch "${MANUAL_URL}/${name}" "${MANUAL_NEW}/${name}" || return 1
    done < "${MANUAL_NEW}/SHA256SUMS"
    (cd "$MANUAL_NEW" && sha256sum --check --quiet SHA256SUMS) || return 1
    rm -rf "$MANUAL_DIR" && mv "$MANUAL_NEW" "$MANUAL_DIR" || return 1
    log "updated the manual"
}

if [ "$(id -u)" -eq 0 ]; then
    log "refusing to run as root; use the dedicated deploy account"
    exit 1
fi

exec 9>"$LOCK_FILE"
if ! flock -n 9; then
    log "another deployment is already in progress; aborting"
    exit 1
fi

if [ ! -d "${REPO_DIR}/.git" ]; then
    log "no git repository at ${REPO_DIR}"
    exit 1
fi

cd "$REPO_DIR"

log "fetching ${REMOTE_REF}"
git fetch --prune "$REMOTE" "$BRANCH"
git reset --hard "$REMOTE_REF"

DEPLOYED_COMMIT="$(git rev-parse HEAD)"
log "building ${BRANCH} at ${DEPLOYED_COMMIT}"

BUILD_DIR="$(mktemp -d "${REPO_DIR}/.deploy.XXXXXX")"

"$HUGO_BIN" \
    --gc \
    --minify \
    --environment "$HUGO_ENVIRONMENT" \
    --baseURL "$BASE_URL" \
    --destination "${BUILD_DIR}/public"

if ! update_manual; then
    log "could not update the manual; keeping the copy already here"
fi
if [ -d "$MANUAL_DIR" ]; then
    mkdir -p "${BUILD_DIR}/public/manual"
    ln "$MANUAL_DIR"/a-freecad-manual* "${BUILD_DIR}/public/manual/"
fi

OLD_PUBLIC="${PUBLIC_DIR}.old"
rm -rf "$OLD_PUBLIC"
if [ -d "$PUBLIC_DIR" ]; then
    mv "$PUBLIC_DIR" "$OLD_PUBLIC"
fi
mv "${BUILD_DIR}/public" "$PUBLIC_DIR"

log "deployed ${BRANCH} at ${DEPLOYED_COMMIT}"
logger -t website-deploy "Deployed $(git rev-parse --short origin/main)"
