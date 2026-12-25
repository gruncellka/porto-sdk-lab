# Changelog

[Unreleased]

- Pin 2027 tariff checkouts. Mark calibrations use `wire` and `mark_profile`; the Python overlay installs the SDK before local resources.
- Public freeze adds `products`, `envelopes.match`, dated `format`, and `asOf` on catalog reads.
- Product `format` keeps dated thickness. Face fit stays on `envelope_ids`. Max weight follows live priced graph tiers.
- Resolve treats thickness as optional. Omitted thickness still resolves and `Porto.format` informs the live bound. Supplied thickness that misses the bound is rejected. Face height is not pack thickness.
- Order matrix reads porto-data weight maps, writes Midibrief wire cells, and skips cells outside product life.
- Parity report records the pinned Deutsche Post tariff steps.

## 0.2.0 - 2026-11-04

### Added

- Public surface records `PortoStatus`, carrier event time, sanitized `provider_raw`, and purchased feature kinds.
- `PROOF_FEATURE_KINDS` is the proof subset. `tracking` is not in that set.
- Naming check for new SDK definitions.

### Changed

- `ProviderCapabilities` is `mark`, `track`, and `wallet`.
- Deutsche Post live tracking is the `shipment` wire with a base URL. Internetmarke does not poll.

## 0.1.0 - 2026-08-29

Initial release
