# Profile redesign — review notes

## Audit of the supplied project

The original repository contained two long README variants (525 English lines and 578 Persian lines), a bilingual setup note, two GitHub Actions workflows, and a collection of duplicated visual assets.

The live GitHub repository rendered the profile as a dense sequence of sections: identity, a four-stage experience graphic, capabilities, technology ecosystem, four project cards, engineering process, statistics, a contribution animation, philosophy, and contact links. The content was thoughtful, but the amount of repeated narrative, badge-heavy header, multiple generated cards, and several third-party visual services made the page feel more like a dashboard than a focused portfolio.

The supplied implementation also carried a sizeable asset maintenance surface: paired light/dark versions of the hero, process diagrams, experience diagrams, project cards, statistics cards, and language cards. The separate English and Persian pages repeated most of that material, while parts of the layout relied on nested HTML tables and manually adjusted direction attributes.

## Redesign decisions

- Rebuilt both README files around one concise content hierarchy: profile, engineering experience, technical toolkit, selected projects, engineering approach, and links.
- Kept the English profile as GitHub's default README and added a visible, bidirectional English/Persian switch.
- Added a Persian-specific, right-weighted hero; the Persian name and role are rendered as live RTL text below it so glyph shaping does not depend on SVG font support.
- Replaced the previous MR treatment with a new geometric monogram and a theme-aware four-hero set.
- Used local SVG artwork instead of remote badges, profile counters, generated stats cards, icon CDNs, and the contribution-snake branch.
- Removed the statistics and snake workflows because the profile no longer depends on those generated assets. Added a lightweight validation workflow instead.
- Kept project links and descriptions tied to the public repositories and live project pages.

## Content sources and accuracy

The project preserves the existing profile's documented roles and the contribution to 13 education-sector information systems. It also incorporates details shown on the linked public CV: the split between two systems focused primarily on coding/implementation and eleven systems with broader analysis/design/support responsibilities; 300+ independent software projects during 2019–2021; and development-team leadership responsibilities.

The four project descriptions are based on their public repository descriptions:
- **MR Workspace** — workspaces, teams, projects, boards, tasks, access control, and reporting; the repository README documents Next.js, React, Express, TypeScript, and SQLite.
- **LanEst** — land/property management, organisational structure, document workflows, GIS/spatial data, and reporting.
- **M_Ai** — a 12-chapter AI and Agentic AI learning roadmap.
- **Personal Portfolio** — a portfolio presenting software-engineering capabilities, experience, and projects.

No email address, phone number, additional qualification, or unsupported achievement was added to the profile README.

## Technical validation

The project includes standard-library checks for:
- both language files and their reciprocal language links;
- explicit LTR/RTL markers and matching section coverage;
- local image references and missing assets;
- SVG XML structure and required viewBox metadata;
- the four selected project repository links.

Run:

```bash
python3 -m unittest discover -s tests -v
python3 scripts/validate_profile.py
```

## GitHub-rendering boundary

The original live profile and repository were reviewed on GitHub. The linked CV and M_Ai live page exposed readable content; the Render-hosted LanEst and portfolio pages resolved to page titles, but the browser reader did not expose their app text. The edited files have not been pushed to the remote repository from this archive-building environment, so GitHub's production renderer cannot yet display the new version. Local validation confirms file references, SVG syntax/rendering, language structure, and project-link targets in the source; the final visual check in GitHub should be performed after pushing the archive contents to the profile repository.
