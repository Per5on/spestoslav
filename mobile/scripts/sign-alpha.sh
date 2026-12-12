#!/usr/bin/env bash
# Called only by the manually approved alpha packaging job, after Gradle exits.
set -euo pipefail
umask 077
: "${ALPHA_KEYSTORE_BASE64:?Missing alpha keystore}"
: "${ALPHA_STORE_PASSWORD:?Missing store password}"
: "${ALPHA_KEY_PASSWORD:?Missing key password}"
: "${ALPHA_KEY_ALIAS:?Missing alias}"
: "${ALPHA_CERT_SHA256:?Missing pinned certificate}"
pin=${ALPHA_CERT_SHA256//:/}
[[ $pin =~ ^[[:xdigit:]]{64}$ && $ALPHA_KEY_ALIAS != androiddebugkey ]]
key=$(mktemp "$RUNNER_TEMP/alpha.XXXXXXXX")
trap 'rm -f -- "$key"' EXIT
printf '%s' "$ALPHA_KEYSTORE_BASE64" | base64 --decode >"$key"
unset ALPHA_KEYSTORE_BASE64
digest=$(keytool -exportcert -alias "$ALPHA_KEY_ALIAS" -keystore "$key" -storepass:env ALPHA_STORE_PASSWORD | sha256sum | cut -d' ' -f1)
[[ $digest == "${pin,,}" ]]
out=android/app/build/outputs
signer="$ANDROID_HOME/build-tools/$(ls "$ANDROID_HOME/build-tools" | sort -V | tail -1)/apksigner"
apk="$out/apk/release/app-release.apk"
"$signer" sign --ks "$key" --ks-key-alias "$ALPHA_KEY_ALIAS" --ks-pass env:ALPHA_STORE_PASSWORD \
  --key-pass env:ALPHA_KEY_PASSWORD --out "$apk" "$out/apk/release/app-release-unsigned.apk"
cert=$("$signer" verify --print-certs "$apk")
[[ $cert != *"Android Debug"* ]]
[[ $(awk '/certificate SHA-256 digest:/ {print $NF}' <<< "$cert") == "$digest" ]]
if [[ ${PREPARE_BUNDLE:-false} == true && $PREVIEW_ABI == universal ]]; then
  bundle="$out/bundle/release/app-release.aab"
  jarsigner -keystore "$key" -storepass:env ALPHA_STORE_PASSWORD -keypass:env ALPHA_KEY_PASSWORD "$bundle" "$ALPHA_KEY_ALIAS"
  jarsigner -verify "$bundle"
  fingerprint=$(keytool -printcert -jarfile "$bundle" | awk '/SHA256:/ {print $2}' | tr -d ':' | tr '[:upper:]' '[:lower:]')
  [[ $fingerprint == "$digest" ]]
fi
