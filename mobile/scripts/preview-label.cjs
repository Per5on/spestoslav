function androidVariant(preview) {
  const variant = preview.androidVariant ?? "standard";
  if (!["standard", "hybrid", "arm64-only"].includes(variant))
    throw new Error("Invalid Android variant");
  return variant;
}

module.exports = { androidVariant };
