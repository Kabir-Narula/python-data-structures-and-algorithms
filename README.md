# Data Structures and Algorithms in Python

The site is published at
[https://kabir-narula.github.io/python-data-structures-and-algorithms/](https://kabir-narula.github.io/python-data-structures-and-algorithms/).

A Python-only edition of Seneca College's
[Data Structures and Algorithms](https://seneca-ictoer.github.io/data-structures-and-algorithms/)
notes by Catherine Leung. Every page of the original is reproduced, all code is in
Python, and pages that only had prose now include Python implementations. New material
is marked on each page with an "Added for the Python edition" box.

## Layout

- `site/` - the Docusaurus website (pages live in `site/docs/`)
- `code/` - every implementation from the notes as a runnable, self-testing Python file
- `_scrape/` - the script used to convert the original site's pages

## Run the site

```bash
cd site
npm install
npm start          # dev server at http://localhost:3000
npm run build      # static site in site/build
```

## Run the code

```bash
python code/run_all.py                  # runs every example's self-tests
python code/E-Lists/doubly_linked_list.py
```

## License

The original notes are © 2022 Catherine Leung and Seneca College, licensed under
[Creative Commons Attribution 2.5 Canada](https://creativecommons.org/licenses/by/2.5/ca/).
This adaptation is distributed under the same license.
