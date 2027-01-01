# Location selection

The shared locality selector is deliberately limited to settlements with at least one currently present, active vendor branch in a supported app category. A settlement with no matching vendor is excluded; do not expose the full imported locality catalogue merely because a locality record exists.

Eligibility is based on active `StoreBranch` records joined to active `Retailer` and `Category` records for the supported categories: groceries, technology and conventional fuel (including the legacy `FOOD` category code where still present). Alternative-fuel station records alone do not make a settlement eligible for the locality selector. The selector must not reintroduce EV or Метан as fuel choices.

Keep the locality selector distinct from station matching and station-directory retention. The approved Level A station rule is:

- Preserve each eligible station row even when it has no canonical locality ID.
- Retain the source locality/settlement text and available municipality/region context.
- Preserve source and match-level provenance.
- Do not present an ambiguous municipality- or region-level match as an exact locality match.

The nationwide Работно време directory is a separate static list of actual vendor branches grouped by category and chain. It does not expand the locality selector or require the user to select a locality.

The owner removed postal search/storage, mode buttons and the interior “Местоположение” label on 15 November 2026. GPS, OSM, current-position and radius flows remain excluded. Historical postal/coordinate data references do not authorize restoring these features.

See [the project communication record](../PROJECT_COMMUNICATION.md) for the later owner-approved Level A and vendor-eligibility decisions. Historical preview material is in docs/archive and is not the authority for current behavior.
