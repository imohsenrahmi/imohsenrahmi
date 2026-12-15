# Profile repository setup

This repository is the special GitHub profile repository for **`imohsenrahmi`**. GitHub displays `README.md` on the profile page when this repository is public and the repository name matches the username.

## Files

```text
.
├── README.md                 # English profile (default)
├── README.fa.md              # Persian profile (RTL)
├── BRAND-GUIDE.md            # Identity and visual-system notes
├── PROJECT-REVIEW.md         # Audit findings and validation scope
├── SETUP.md                  # This guide
├── SETUP-FA.md               # Persian setup guide
├── profile/
│   ├── hero-en-dark.svg
│   ├── hero-en-light.svg
│   ├── hero-fa-dark.svg
│   ├── hero-fa-light.svg
│   ├── mr-mark-dark.svg
│   ├── mr-mark-light.svg
│   └── mr-monogram-concept.png
├── scripts/
│   └── validate_profile.py
├── tests/
│   └── test_profile.py
└── .github/workflows/
    └── validate-profile.yml
```

## Apply the redesign

1. Clone the profile repository:

   ```bash
   git clone https://github.com/imohsenrahmi/imohsenrahmi.git
   cd imohsenrahmi
   ```

2. Replace the repository contents with the files in this archive. Keep the directory structure shown above.
3. Review both README files and update any professional details that have changed.
4. Commit and push to the default branch:

   ```bash
   git add .
   git commit -m "Redesign bilingual GitHub profile"
   git push origin main
   ```

5. Open [the GitHub profile](https://github.com/imohsenrahmi) and review the published README in both GitHub themes.

## Language behaviour

GitHub profile READMEs are static Markdown documents; they do not run custom JavaScript. The language switch is therefore a direct, accessible link between:

- `README.md` — English, left-to-right, and GitHub's default profile view.
- `README.fa.md` — Persian, right-to-left.

Both documents have the same content structure and theme-aware hero artwork.

## Validation

Run the checks locally with Python 3 (standard library only):

```bash
python3 -m unittest discover -s tests -v
python3 scripts/validate_profile.py
```

The `Validate profile README` GitHub Actions workflow runs the same checks on pushes and pull requests. It needs read-only repository permissions; no secrets or write permissions are required.

## Visual assets

All README hero images and monogram variants are stored locally under `profile/`. The `<picture>` elements select a dark or light hero based on the viewer's GitHub theme. No external badge, statistics, icon, or contribution-animation service is required for the profile to render.

To change the identity, edit the SVG files directly. Keep each SVG self-contained: do not add scripts, external stylesheets, remote image references, or embedded web fonts.
