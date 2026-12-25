# Changelog

All notable changes to this repository are documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

## [1.0.0] - 2026-12-25

### Added
- Photography director skills under `skills/`: `character-expression-director`
  (60-emotion expression lexicon with FACS-based action units, image prompts
  and 6-second expression-change video timelines),
  `vibeshot-candid-photography` (lifelike candid portrait prompts with
  unconventional angles and natural occlusion),
  `character-candid-photography` (adult character COS candid photography
  prompts, fictional consensual staging), and `summer-boyfriend-pov`
  (one standalone summer swimwear candid photo of adults, partner/friend POV).
- Source and license notes for the photography skills in
  `agents-skills/THIRD_PARTY_SKILLS.md`, including skills deliberately
  excluded because their third-party license could not be verified.

### Changed
- README installable-skills table now lists 24 skills.

## [0.3.0] - 2026-12-21

### Added
- Developer workflow skills under `skills/`: `defect-discovery` and
  `defect-fixing-verification-loop` (four-phase latent-defect procedure,
  vendored from Chisiki1/muse-agent-operations-kit under MIT, see
  `third_party_licenses/`), `grounded-prompt-gate` (research grounding,
  length/element checks, and paid-generation accounting), and
  `research-first` (check X, GitHub and forums for existing solutions
  before building).
- Third-party attribution for the vendored defect skills in
  `agents-skills/THIRD_PARTY_SKILLS.md`.

### Changed
- README installable-skills table now lists 20 skills.

## [0.2.0] - 2026-12-17

### Added
- Video-direction skills under `skills/`: `face-lock-video` (identity-locked
  image-to-video with a DeepFace acceptance gate), `photo-env-video`
  (photo-environment-adaptive replication, with `fetch_hot.py` hot-list
  helper), `video-script-director` (script package with 14-field shot table
  and per-shot cost), and `first-frame-video-director` (first-frame prompts:
  face goes to the image, words only direct motion).
- Third-party method attributions and license notes for the new skills in
  `agents-skills/THIRD_PARTY_SKILLS.md`.

### Changed
- README installable-skills table now lists 16 skills.

### Added (previously unreleased)
- English introduction and full installable-skills table in README.
- `CHANGELOG.md`, `CONTRIBUTING.md`, and issue templates.

## [0.1.0] - 2026-11-20

### Added
- `pose-gallery-director` skill fused with photography directors (PR #1).
- Initial public release (2026-10-22): installable skills under `skills/`,
  workflow skills under `agents-skills/`, image-generation directors,
  Codex `AGENTS.md` reference rules, and validation scripts.
