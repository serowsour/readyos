# Ready OS — FOSS-first licensing and redistribution policy

**Status:** Working policy draft; required release gate  
**Scope:** Ready OS source code, installed packages, installer/ISO contents, artwork, icons, fonts, documentation and release media.

> This document is a project compliance process, not legal advice or a guarantee that distribution is risk-free. A qualified lawyer should review the release model before commercial distribution.

## 1. Core rule

Ready OS must not ship a component merely because it is free to download, popular, available in a package repository, or described as "open source". Before inclusion in an ISO or Ready OS package repository, its exact upstream project, version, license and redistribution conditions must be identified and recorded.

No license removes all legal risk. Copyright, license compliance, patents, trademarks, privacy, export controls and third-party rights are separate issues.

## 2. FOSS-first default

The default Ready OS installation and official Ready OS package set should contain only components whose source and redistribution rights have been reviewed and recorded.

- Prefer packages from the official Arch repositories for the first prototype.
- Do not silently include AUR packages or packages from unreviewed third-party repositories.
- Do not bundle proprietary applications, proprietary codecs, proprietary browser add-ons, paid fonts or commercial assets in the FOSS default.
- If a future hardware-compatibility exception requires non-free firmware or a proprietary driver, keep it in a clearly separated, opt-in component group with its exact license and origin disclosed.
- Do not describe a build as "100% free software" or "fully open source" until its complete shipped package and firmware manifest has been audited.

A FOSS-only build may have less hardware, media or game compatibility. Ready OS must explain this trade-off rather than silently adding non-free components.

## 3. Software license handling

Every shipped software component keeps its own upstream license. Ready OS is an aggregate distribution; it must not pretend that all included packages are relicensed under one project license.

- Record the SPDX license identifier or expression for every package and subcomponent.
- Prefer well-established OSI-approved licenses when choosing a license for new Ready OS code, after reviewing the actual terms.
- Permissive licenses such as MIT, BSD-2-Clause, BSD-3-Clause and Apache-2.0 often have relatively simple notice conditions, but those conditions still have to be met.
- Copyleft licenses such as GPL, LGPL and MPL are not automatically excluded. They are valid FOSS licenses; the release must satisfy the exact version's source, notice, modification, relinking and other applicable requirements.
- Never assume that one license's rules apply to another project or to every file in a large repository.
- Do not copy code or assets from an online page, screenshot, icon pack or repository unless the applicable license and provenance are clear.

For every binary release, retain the exact source version and build inputs needed to satisfy applicable source-code obligations. Where a license requires source distribution or a written offer, make that source obtainable in the required manner and for the required period. Include the relevant license texts, copyright notices and modification notices. Review GPL/LGPL/MPL details individually; do not rely on a one-line label alone.

## 4. Artwork, icons, fonts and other assets

Assets require their own review; a software package's license does not automatically cover its logo, screenshots, website content, fonts or artwork.

- Prefer Ready OS-created assets, CC0 artwork, or artwork with a clear license that permits the intended distribution and modification.
- Record artist/creator, source URL, exact version or download date, license and required attribution.
- For fonts, verify the exact font license and any reserved-font-name or redistribution conditions; do not assume all free-to-download fonts are open.
- Do not use "non-commercial" or "no-derivatives" material in a distributable, modifiable OS theme without a specific legal review.
- Do not copy another operating system's icons, wallpapers, sounds, logos or distinctive interface artwork.
- Keep upstream project logos separate from Ready OS branding and follow each project's brand/trademark policy.

The ReadyOS icon artwork and wallpaper collection are declared CC0-1.0 in their asset documentation and package metadata. That dedication applies only to those original visual assets; it does not set the license for GTK/QML application source or the repository as a whole.

## 5. Trademarks and project names

Copyright permission is not trademark permission.

Ready OS must use its own name, logo, iconography and visual identity. Factual statements such as "based on Arch Linux" must not imply approval, sponsorship or official affiliation. Do not copy the Arch Linux logo into Ready OS branding. Arch Linux's published trademark policy places restrictions on commercial use and certain uses of its marks; obtain permission or legal advice before a commercial release that relies on those marks.

The same review applies to the KDE, XFCE, Openbox, Mozilla, Brave and other upstream names and logos. Names may be used for accurate identification where allowed; logos and brand assets require a separate check.

## 6. Required third-party inventory

Before every ISO or repository release, create a machine-readable SBOM and a human-readable third-party notice inventory from the exact build manifest.

Each record should include, where applicable:

- component and package name;
- exact version and source repository;
- upstream project URL;
- SPDX license identifier/expression;
- copyright holder or notice;
- source package/source-code location;
- redistribution status and any exclusions;
- local modifications and patch references;
- required notices, attribution and license-text file;
- trademark or other special restrictions;
- whether the component is part of the FOSS default, optional FOSS bundle, or non-free exception.

Use SPDX identifiers and the current SPDX license list as the canonical vocabulary. Automated scanners can help find missing or inconsistent metadata, but they do not replace manual license review or legal interpretation. Arch package metadata must be checked against upstream license files when a package is selected for release.

## 7. Release gate

A release must be blocked when any shipped component has:

- no identified license;
- a license expression that cannot be resolved;
- unclear redistribution rights;
- missing required notices or source material;
- an unresolved trademark/brand restriction;
- an unreviewed binary blob, font, codec, driver or firmware file.

Any exception must be recorded with the exact component, reason, user-facing disclosure, approval and distribution scope. The project must not hide an exception inside a generic "free apps" bundle.

## 8. Project license decision remains separate

This policy does not choose the final license for all Ready OS source code. That project-wide decision remains open in the master plan. Each new component must nevertheless carry a clear license before public distribution. The icon artwork's CC0-1.0 dedication is limited to the icon directory and does not set the license for the repository as a whole.

## 9. References

- SPDX License List: <https://spdx.org/licenses/>
- Open Source Initiative, approved licenses: <https://opensource.org/licenses>
- Open Source Initiative, FAQ on license conditions: <https://opensource.org/faq>
- Arch Linux Trademark Policy: <https://terms.archlinux.org/docs/trademark-policy/>
- CC0-1.0 legal code: <https://creativecommons.org/publicdomain/zero/1.0/legalcode>

Last reviewed: 2026-12-28.


## Optional proprietary components

Ready OS may eventually offer a separately named and clearly labelled **Optional / Non-free Add-ons** channel for proprietary applications requested by the owner or user. This does not change the FOSS-first base image or the Ready OS visual-asset licenses.

Before a proprietary add-on is published, record:
- the exact upstream source and publisher;
- the license/EULA and redistribution rights;
- package provenance and cryptographic integrity checks;
- update and removal behavior;
- whether the component is fetched directly from the vendor or built through a community recipe such as an AUR PKGBUILD.

The user must be told when an application is proprietary and must explicitly select it. AUR helpers are convenience tools, not trust or signature mechanisms. Unreviewed AUR build recipes must not be added to the default image.


## First-party proprietary applications and repository visibility

A first-party Ready OS application may use a proprietary licence even when it is built with Rust and open-source GTK/system libraries. The application source licence does not replace or relicense its dependencies. Each package must preserve dependency notices, copyright statements and required source/offer obligations.

“Proprietary” does not automatically mean “source code kept secret.” The main Ready OS GitHub repository is currently public. If the owner wants confidential first-party source, it must be moved to a private repository or another controlled source location before the private implementation is committed. This is a separate decision from choosing a proprietary licence. Do not change repository visibility without explicit approval.

Ready Credits must be generated from the exact package and asset manifest shipped in the release. The product identity must remain Ready OS; accurate technical attribution may say “based on Arch Linux” and identify upstream projects. Never imply that Arch Linux endorses or sponsors Ready OS.
