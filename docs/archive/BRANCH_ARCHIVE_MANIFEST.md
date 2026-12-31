# Branch archive manifest

Checked 2026-12-30 against the live GitHub branch list and open pull requests.

These are ref copies, not folder moves: each `Archive/<original>` branch points to the exact same commit as the original branch at verification time. All 24 pairs matched SHA and none of the original names was an open PR head or base.

**Final status — 30 December 2026:** the owner rechecked all 24 original/archive SHA pairs locally and deleted all 24 original remote refs. A subsequent live GitHub branch-list check found all 24 Archive refs present and zero original names remaining. No retained active branch was included in the deletion list.

| Original branch | Archive branch | Verified commit SHA | Open PR ref |
|---|---|---|---|
| `Per5on-patch-preview` | `Archive/Per5on-patch-preview` | `8703ff792b3082f0745791771d10ef715e5ba6e8` | No |
| `audit/grocery-sources-20261129` | `Archive/audit/grocery-sources-20261129` | `9eeb6a886658544b8226b9717d8792201970e6c3` | No |
| `build/0.6.0-alpha.2` | `Archive/build/0.6.0-alpha.2` | `15fdc814ba240ed3a40cbcf687df72d51fde910e` | No |
| `build/0.6.0-alpha.3` | `Archive/build/0.6.0-alpha.3` | `286ef9ae9492c3b2ac6368f3898787c16251d53b` | No |
| `cleanup-streamline` | `Archive/cleanup-streamline` | `155a9b0ce4bbff3124ae95d348a619b2f9e6137e` | No |
| `codex/preview-006` | `Archive/codex/preview-006` | `6ddf88451cfb6e112149800c69063024501f5a87` | No |
| `experiment/three-tab-comparison` | `Archive/experiment/three-tab-comparison` | `73e697fcaba3a28a68cb7b3467ace0da75221b29` | No |
| `feature/app-category-prices` | `Archive/feature/app-category-prices` | `e4db326d0f5f7970292fa0beb287d76044be5aeb` | No |
| `feature/category-prices` | `Archive/feature/category-prices` | `3b6d0c0c698cf6d6d047dc595f2fb0c7cccf02fa` | No |
| `feature/category-prices-api` | `Archive/feature/category-prices-api` | `4bfd77045a14199e2a8bbaf932d46f7f3ed9c768` | No |
| `feature/kolkostruva-loader` | `Archive/feature/kolkostruva-loader` | `f9b4ecf4f1472120e02ad4be727014e5cceb3e65` | No |
| `feature/locality-ekatte` | `Archive/feature/locality-ekatte` | `b71ce870a94930055ee71a3234d6d28b8d807529` | No |
| `fix/android-workflow` | `Archive/fix/android-workflow` | `9aaf20802f1c1a287e17729485b1265827d0d564` | No |
| `fix/build020-retailer-coverage` | `Archive/fix/build020-retailer-coverage` | `7746d0a517aa1a8156179fc0f643d9decf46ee04` | No |
| `fix/build-020-catalogue-api` | `Archive/fix/build-020-catalogue-api` | `d1a409e537fd4024dcd42713f5ed083ccc55566d` | No |
| `fix/category-prices-production` | `Archive/fix/category-prices-production` | `1eaa159e017bc9630e3cf10c34ad62510689a825` | No |
| `fix/price-renewal-api-retry` | `Archive/fix/price-renewal-api-retry` | `590c8ab571f7d841fb02e0ad49eb5c123df709c8` | No |
| `fix/production-price-publication-20261127` | `Archive/fix/production-price-publication-20261127` | `80a11c56c2f8285f65ad411b24b2805b22bd0f84` | No |
| `fix/refresh-neon-transfer-count` | `Archive/fix/refresh-neon-transfer-count` | `a4d4e79cc53193d658619782467ff67d20dd7444` | No |
| `fix/restore-production-fuel-renewal` | `Archive/fix/restore-production-fuel-renewal` | `7ae218b7d969e470a34dd4745347f1046e413264` | No |
| `fix/verify-renewed-price-comparisons` | `Archive/fix/verify-renewed-price-comparisons` | `ed64db27f2143689da436457ad8d40f0060bc9c8` | No |
| `merge/main-into-alpha2m` | `Archive/merge/main-into-alpha2m` | `5fce0dea30c3d20ec6189e34362c8270b0ad067d` | No |
| `ops/neon-preview-data-transfer` | `Archive/ops/neon-preview-data-transfer` | `e76e336f0c10bc023c30e46c4231823c99a298cf` | No |
| `register-android-apk-workflow` | `Archive/register-android-apk-workflow` | `21ff0e1bd2844d9ed26e7b5fe2851364ec414d70` | No |

The original refs listed above have been deleted. Keep all 24 Archive refs. Do not delete `main`, `spestoslav-fresh`, `p3-a-remediation`, protected previews, or any branch referenced by an open PR.
