# Editing and publishing guide

This package is prepared for the GitHub profile repository named **`tharompanha1-ops`**. GitHub displays a profile README when the repository name matches the username and `README.md` sits at the repository root.

## Package structure

```text
README.md
EDITING_GUIDE.md
tools/
└── render_banners.py
assets/
├── banner-dark.gif
├── banner-light.gif
├── banner-dark.svg
├── banner-light.svg
├── fonts/
│   ├── SpaceGrotesk-variable.ttf
│   ├── JetBrainsMono-variable.ttf
│   └── OFL license files
└── icons/
    ├── NOTICE.md
    ├── official technology SVG/PNG marks
    └── github-white.svg
```

Keep `assets/` beside `README.md`; the README uses relative paths. The `tools/` folder and fonts are only needed if you want to regenerate the motion banners. The README is the published source of truth; this guide is not automatically synced into it.

## Publish the profile

1. Create or open the repository named `tharompanha1-ops` on GitHub.
2. Upload `README.md` and the complete `assets/` directory to the repository root. Include `tools/` if you want to keep the banner generator with the profile.
3. Commit the files. GitHub should then display the README on the matching profile page.
4. Preview the profile in both light and dark themes and at a narrow/mobile width.

## Editable personal information

Edit the corresponding text directly in `README.md`:

| Information | Current value | Where it appears |
|---|---|---|
| Name | Rin Tharompanha | Main heading and banner assets |
| Developer identity | RT-CSDevs | Header and banner assets |
| Role | Junior Computer Science Learner · Junior Software Engineer | Header |
| Location | Cambodia | Introduction and banner |
| Nationality | Khmer | Profile details table |
| Education | First-year Science Stream student · TBB (Sok An Thnol Bobek High School) | Introduction and profile details |
| Experience level | Medium | Profile details table |
| Interests | Web development, computer science, AI, microcontrollers, mathematics, technology, physics, chemistry, photography | About and focus sections |
| Languages | Khmer, Japanese, English (intermediate) | Profile details table |

Two entries were normalized for readability and should be confirmed before publishing: **“Japan”** in the supplied language list is rendered as **“Japanese”** (level not specified), and **“Canvas”** is kept exactly as supplied (change it to “Canva” if that was intended). The supplied experience level “Medium” is included as written and can be updated or removed.

## Updating technologies and logos

- Edit the logo groups and labels in the `Technology stack` section of `README.md`.
- Add a tool only if you use it or are actively learning it; avoid implying mastery unless that is accurate.
- The local logos are brand marks sourced from [Simple Icons](https://simpleicons.org/) (CC0 project; individual brand marks may have separate usage guidelines). The Visual Studio Code icon is from the [Microsoft VS Code repository](https://github.com/microsoft/vscode). Brand names and marks remain the property of their owners; display them without implying endorsement.
- Update `Current focus` and `Learning journey` when your priorities change.
- No backend technology was supplied, so the public README leaves backend tools out; add them only when you use them or are actively learning them.
- Docs, Slides, Sheets, Word, and Excel are listed as productivity tools; keep, remove, or rename them to match what you use.

## Adding future projects

The published README currently omits an empty projects block because no project details were supplied. When you have a real project to feature, add a `## Selected projects` section between `Toolkit` and `Learning journey`, then duplicate a card for each project:

```md
### [Project name](REAL_REPOSITORY_URL)
One sentence explaining what it does or what you learned.

- **Stack:** technologies actually used
- **Status:** In progress / Complete / Maintained
- **Demo:** [Live demo](REAL_DEMO_URL) — remove this line if none exists
- **Preview:** ![Descriptive alt text](assets/project-previews/project-name.png) — optional
```

Replace every sample value with verified information. Do not publish placeholder URLs such as `REAL_REPOSITORY_URL` or `REAL_DEMO_URL`. Only add a preview image after placing it in `assets/project-previews/`.

## Changing social links

Edit the `Connect` list in `README.md`. The current GitHub, email, Facebook, and TikTok links were copied from the supplied details. Add a personal website, LinkedIn, or another platform only after you have its correct URL; unprovided links are intentionally omitted rather than shown as empty placeholders.

## Motion banners and typography

The README uses animated GIF banners for normal viewing and SVG banners as static fallbacks for reduced-motion preferences and older renderers. The motion is deliberately subtle: a slow orbital highlight, a soft scan beam, and a moving circuit point—no rapid flashes, JavaScript, or CSS animation.

The banner typography is rendered with **Space Grotesk** for display text and **JetBrains Mono** for technical labels. The font files and their SIL Open Font License texts are included under `assets/fonts/`; the README makes no external font requests.

To regenerate both GIFs:

1. Install Python 3 and Pillow: `python -m pip install Pillow`.
2. Edit the text constants near the top of `tools/render_banners.py` (`NAME`, `IDENTITY`, `ROLE`, `TAGLINE`, and `TOPICS`).
3. Run `python tools/render_banners.py` from the repository root.
4. If changing the wording, also update the matching text in `assets/banner-dark.svg` and `assets/banner-light.svg` so the static fallbacks match.

The two SVGs are also directly editable. Keep their accessible `<title>` and `<desc>`, dimensions, and high-contrast theme colors intact.

## Final check

- `README.md` is at the repository root and the repository name matches the username.
- Both GIFs, both SVG fallbacks, and every local icon path referenced in the README exist.
- The dark and light banners render; the static version is selected when reduced motion is requested where the viewer supports it.
- All public project and social links point to real destinations.
- No sample project URLs remain outside the commented template.
- Review the language-list spelling and the “Canvas” spelling before publishing.
- Preview in both GitHub themes and on a narrow screen.
