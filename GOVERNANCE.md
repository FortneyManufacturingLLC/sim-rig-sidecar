<!-- SPDX-License-Identifier: CC-BY-SA-4.0 -->
# Governance

This repository is maintained by Fortney Manufacturing LLC and holds the
design for the **Sim-Rig-Sidecar**, a 1530 extrusion sidecar with a rear
server rack, plexiglass panels and a Fractal Design Torrent deck for the
Fortney sim rig.

## Stewardship

- Fortney Manufacturing LLC serves as maintainer and steward of the
  repository's original work (sidecar geometry, 1530 layout and cut list,
  plexiglass panels, Torrent deck placement, fit-check logic, STEP exports,
  viewer assets and documentation).
- The Fortney sim rig (`sim-rig`) and the Fractal Design Torrent reference
  model (`fractal-torrent`) are separate repositories consumed at pinned
  commits. Fractal Design's underlying product design and trademarks are not
  owned by Fortney Manufacturing LLC.
- The project follows the Fortney Manufacturing LLC Open Source, Community
  Stewardship & Intellectual Property Policy:
  https://github.com/FortneyManufacturingLLC/governance#readme

## Decisions and changes

- Technical changes are made through issues and pull requests. Maintainers
  review for fit against the real sim-rig reference, consistency with the
  1530 cut list and the project's licenses and third-party notices.
- The design is a working concept: corner overlaps, rack U layout, deck
  height and the future slide rails are open decisions tracked in
  `docs/SIDECAR_DESIGN.md`.
- Licensing stays component-specific as described in `README.md`, `NOTICE`
  and `THIRD_PARTY_NOTICES.md`. Changes to licensing or commercial terms
  require owner approval.
- Independent forks and alternative implementations are welcome under the
  applicable open-source licenses.

## Community

- Contributions and corrections (measured dimensions, rack gear presets,
  slide-rail models) are welcome; see `CONTRIBUTING.md`.
- No contributor license agreement is currently required for ordinary
  open-source contributions. Before any use that requires broader commercial
  relicensing rights, maintainers will discuss permissions with affected
  contributors.

## Security and safety

See `SECURITY.md`.
