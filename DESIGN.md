# How the 1ACEN profile works

This repository builds [Mudit Chourasiya’s GitHub profile](https://github.com/1ACEN). Python generates the illustrated project cards, activity panels and shared chess board. GitHub Actions assembles the page from Markdown and SVG files.

## Where to make changes

| Task | Start here |
| --- | --- |
| Update a project link, section order or accessible description | [Profile template](profile.md) |
| Edit the illustrations and star field | [Design renderer](design.py) and [Universe artwork](universe.py) |
| Change the public activity summaries | [Activity script](activity.py) |
| Inspect the board or check move handling | [Game state](game.json), [chess logic](game.py) and [game tests](test_game.py) |
| See how the page is published | [Profile workflow](.github/workflows/profile.yml) and [contribution animation](.github/workflows/snake.yml) |

The profile workflow inserts [recent activity](recent.md) and [legal moves](moves.md) into the template, validates the linked local SVGs and writes [README.md](README.md). Make lasting edits in the template or generator because the next render replaces the README.

## Design and credits

[GitSkins](https://www.gitskins.com/docs/themes) supplies the activity widgets. The board accepts legal UCI moves from position-specific issues. Stale or invalid moves leave it unchanged. Icons from [Simple Icons](https://github.com/simple-icons/simple-icons), with an original SQL glyph. Chess powered by [python-chess](https://github.com/niklasf/python-chess).

|Palette|GitSkins preset|Background|
|---|---|---|
|Universe (live)|neon|#000000|

The live profile uses a spectrum of gold, pink, violet and blue against black. Role titles have been removed. Project summaries, social buttons, and section titles are rendered inside starry panels. The GitHub website frame and disclosure controls follow the visitor’s GitHub appearance settings. Every custom panel includes a deterministic star field, with lightweight CSS animations and reduced-motion support. The gallery in [themes/](themes/) contains alternate palette previews.

## V1 theme previews

![neon](previews/neon.svg)

![zen](previews/zen.svg)

## Design references

Original SVGs and Markdown adapted from ideas on the [profile topic](https://github.com/topics/readme-profile). Similar patterns share one component.

- [lowlighter/metrics](https://github.com/lowlighter/metrics) — compact metrics
- [alexandresanlim/Badges4-README.md-Profile](https://github.com/alexandresanlim/Badges4-README.md-Profile) — tool badges
- [rzashakeri/beautify-github-profile](https://github.com/rzashakeri/beautify-github-profile) — grouped profile sections
- [rafaballerini/rafaballerini](https://github.com/rafaballerini/rafaballerini) — inline technology row
- [inttter/md-badges](https://github.com/inttter/md-badges) — short badges
- [Anmol-Baranwal/Cool-GIFs-For-GitHub](https://github.com/Anmol-Baranwal/Cool-GIFs-For-GitHub) — animated icons
- [VishwaGauravIn/github-profile-readme-maker](https://github.com/VishwaGauravIn/github-profile-readme-maker) — short personal intro
- [elidianaandrade/elidianaandrade](https://github.com/elidianaandrade/elidianaandrade) — concise section headings
- [LHRUN/bubble](https://github.com/LHRUN/bubble) — animated identity banner
- [madushadhanushka/github-readme](https://github.com/madushadhanushka/github-readme) — language widget
- [Igorcbraz/GitAscii](https://github.com/Igorcbraz/GitAscii) — modular SVG blocks
- [pudding0503/github-badge-collection](https://github.com/pudding0503/github-badge-collection) — statistics cards
- [KasRoudra/KasRoudra](https://github.com/KasRoudra/KasRoudra) — project links
- [mattrltrent/github_painter](https://github.com/mattrltrent/github_painter) — excluded because it changes contribution history
- [henriquesebastiao/badges](https://github.com/henriquesebastiao/badges) — uniform badge spacing
- [ziadOUA/m3-Markdown-Badges](https://github.com/ziadOUA/m3-Markdown-Badges) — rounded tonal pills
- [syvixor/skills-icons](https://github.com/syvixor/skills-icons) — icon strip
- [zumrudu-anka/zumrudu-anka](https://github.com/zumrudu-anka/zumrudu-anka) — animated intro
- [anshumanjadiya1102/anshumanjadiya1102](https://github.com/anshumanjadiya1102/anshumanjadiya1102) — collapsible content
- [salesp07/salesp07](https://github.com/salesp07/salesp07) — contribution snake
