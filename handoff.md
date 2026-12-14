# Chapter 3 Cells handoff · December 14, 2026

[Student home](https://dr-garcia-composite-cell.netlify.app/)

- [Cell Organelles](https://dr-garcia-cell-organelles.netlify.app/) · 3:53
- [Membrane Transport](https://dr-garcia-membrane-transport.netlify.app/) · 3:46
- [Cell Cycle](https://dr-garcia-cell-cycle.netlify.app/) · 3:04

[Landing page repository](https://github.com/victogarcia4/dr-garcia-chapter-3-cells) · [Cell Organelles handoff](https://github.com/victogarcia4/dr-garcia-cell-organelles/blob/main/handoff.md) · [Membrane Transport handoff](https://github.com/victogarcia4/dr-garcia-membrane-transport/blob/main/handoff.md) · [Cell Cycle handoff](https://github.com/victogarcia4/dr-garcia-cell-cycle/blob/main/handoff.md)

## Navigation

Keep this chapter self-contained. The landing page links only to the three Chapter 3 lessons. Each lesson links to the other two lessons and this home page. Update all four menus together if an address changes. The cards, duration labels and questions are in app/index.html.

## Maintenance

Desktop folder `Chapter 3 Cells` contains the deployable app and a verified chapter-3-cells-netlify.zip. Home has no build step. Each lesson hosts its own video, captions, transcript and practice. The preview images are local, text-free renders of the three films. To refresh, run `python previews.py` with all three sibling project folders, their render caches and Python dependencies available.

Push changes to main and use `netlify deploy --site 10c635bf-870f-4ec2-a0eb-cc14b8a9f596 --dir app --no-build --prod` for the static site. Confirm all twelve directed links work from the production addresses.

## Checks

Chrome checks covered the exact lesson destinations, keyboard focus, preview loading, 320 to 1366 pixel layouts, 200% text, high contrast and extra spacing. Human accessibility, screen reader and mobile device review remain open.
