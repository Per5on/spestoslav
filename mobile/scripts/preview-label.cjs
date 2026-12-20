const mixedAlpha = /^alpha[1-9]\\d*M$/;
const prerelease = /^\\d+\\.\\d+\\.\\d+-(?:alpha|beta)\\.[1-9]\\d*$/;

function validLabel(label) {
  return typeof label === "string" &&
    (/^\\d+(?:\\.\\d+){0,2}(?:-hybrid)?$/.test(label) || mixedAlpha.test(label) || prerelease.test(label));
}

function isMixedLabel(label) {
  return validLabel(label) && (label.endsWith("-hybrid") || mixedAlpha.test(label));
}

function androidVariant(preview) {
  const variant = preview.androidVariant ?? (isMixedLabel(preview.label) ? "hybrid" : "standard");
  if (!["standard", "hybrid", "arm64-only"].includes(variant)) throw new Error("Invalid Android variant");
  return variant;
}

module.exports = { validLabel, isMixedLabel, androidVariant, prerelease };
