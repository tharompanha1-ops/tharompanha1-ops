# Editing and publishing guide

This package is prepared for the GitHub profile repository named **`tharompanha1-ops`**. GitHub displays a profile README when the repository name matches the username and `README.md` sits at the repository root.

## Files

```text
README.md
EDITING_GUIDE.md
assets/
├── banner-dark.svg
└── banner-light.svg
```

Keep the `assets/` directory beside `README.md`; the README uses relative image paths. The README is the published source of truth. This guide is an editing aid and is not automatically synced into it.

## Publish the profile

1. Create or open the repository named `tharompanha1-ops` on GitHub.
2. Upload `README.md` and the complete `assets/` directory to the repository root. Keep the filenames unchanged unless you also update the paths in the README.
3. Commit the files. GitHub should then display the README on the matching profile page.
4. Preview the profile in both light and dark themes and at a narrow/mobile width.

## Editable personal information

Edit the corresponding text directly in `README.md`:

| Information | Current value | Where it appears |
|---|---|---|
| Name | Rin Tharompanha | Main heading and banner SVGs |
| Developer identity | RT-CSDevs | Header and banner SVGs |
| Role | Junior Computer Science Learner · Junior Software Engineer | Header |
| Location | Cambodia | Introduction and banner |
| Nationality | Khmer | Profile details table |
| Education | First-year Science Stream student · TBB (Sok An Thnol Bobek High School) | Introduction and profile details |
| Experience level | Medium | Profile details table |
| Interests | Web development, computer science, AI, microcontrollers, mathematics, technology, physics, chemistry, photography | About and focus sections |
| Languages | Khmer, Japanese, English (intermediate) | Profile details table |

Two entries were normalized for readability and should be confirmed before publishing: **“Japan”** in the supplied language list is rendered as **“Japanese”** (level not specified), and **“Canvas”** is kept exactly as supplied (change it to “Canva” if that was intended). The supplied experience level “Medium” is included as written; adjust or remove it if you prefer a more specific description.

## Updating technologies

- Edit the `Technology toolkit` table in `README.md`.
- Add a tool only if you use it or are actively learning it; avoid implying mastery unless that is accurate.
- Replace the backend placeholder only when you have a real backend technology to list.
- Update `Current focus` and `Learning journey` when your priorities change.
- The README currently lists Docs, Slides, Sheets, Word, and Excel as productivity tools; keep, remove, or rename them to match what you use.

## Adding future projects

The `Selected projects` section includes a commented template. Copy it once per project, paste it outside the HTML comment, and replace every sample value with verified information:

- A concise description of the project and your contribution.
- The technologies actually used.
- A real repository URL.
- A live demo URL only if one exists; remove that line otherwise.
- A clear status such as `In progress`, `Complete`, or `Maintained`.
- An optional preview image stored under `assets/project-previews/` with descriptive alt text.

Do not leave sample URLs such as `example.com` or `username/repository` in a published project entry. The commented template is not shown on GitHub until copied out of the comment.

## Changing social links

Edit the `Connect` list in `README.md`. The current GitHub, email, Facebook, and TikTok links were copied from the supplied details. Add a personal website, LinkedIn, or another platform only after you have its correct URL; unprovided links are intentionally omitted rather than shown as empty placeholders.

## Updating the banner

The README selects `banner-dark.svg` or `banner-light.svg` using GitHub-supported `<picture>` theme sources, with the light banner as a fallback. If you change the name, title, or tagline, update the matching text in **both** SVG files so the design remains consistent in light and dark themes.

The banners use only local SVG shapes, text, and gradients—no external fonts, scripts, or image services. Keep the `viewBox`, image dimensions, text contrast, and accessible title/description intact. The font stack falls back to common system fonts.

## Final check

- `README.md` is at the repository root and the profile repository name matches the username.
- Both banner files exist at the paths used in the `<picture>` element.
- All public project and social links point to real destinations.
- No sample project URLs remain outside the commented template.
- Review wording, language levels, and the “Canvas” spelling before publishing.
- Preview in both GitHub themes and on a narrow screen.
