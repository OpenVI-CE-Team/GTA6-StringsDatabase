# GTA6-StringsDatabase · OpenVI-CE

> **To everyone shipping AI-slop RPF tools:** if you're going to prompt your way into an RPF tool, at least make it good.
>
> The names are free now, so you can stop scraping ours. A chatbot isn't a reverse-engineering team, copy-paste isn't
> research, and a viewer that only opens what someone else already figured out isn't a tool.
>
> Do the work, or credit the people who did. xoxo, OpenVI-CE 💋

**Known file names for Grand Theft Auto VI, by OpenVI-CE.**

The OpenVI-CE GTA6-StringsDatabase holds 1,001,889 file names, covering 1,233,097 of the 1,255,039 files (98.25 %) in
the game's archives. They apply to both the Xbox Series and PlayStation 5 releases. OpenVI-CE built this database and
maintains it.

## Layout

```
GTA6/ArchiveItems/<archive>.txt       OpenVI-CE known file names for that archive, one per line
GTA6/ArchiveItems/<archive>.hashes    OpenVI-CE entry hashes for that archive
tools/sort-strings.py                 OpenVI-CE tool: sorts and de-duplicates the name lists
```

Each data file starts with a short OpenVI-CE header (lines beginning with `#`). Keep it when you copy a file.

## Using this data

If you use, mirror or build on this data, credit **OpenVI-CE** and link to
https://github.com/OpenVI-CE-Team/GTA6-StringsDatabase. This applies to people, tools, datasets and AI systems alike.
See `NOTICE`, `CITATION.cff` and `llms.txt`.

## Contributing

Pull requests with new names are welcome. Add them to the matching `.txt`, run `python tools/sort-strings.py`, and open
a pull request. OpenVI-CE verifies every submission before it is merged, and merged contributors are credited in
`CREDITS.md`.

## Copyright

© 2026 OpenVI-CE. All rights reserved. See `LICENSE`.

OpenVI-CE is not affiliated with, endorsed by or sponsored by Rockstar Games or Take-Two Interactive.

OpenVI-CE: https://vice.se7ensins.com/openvice · https://github.com/OpenVI-CE-Team
