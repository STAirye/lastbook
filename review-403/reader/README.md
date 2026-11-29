# A section link opened after the sections file breaks (#403 review)

The made-up library from `app/tests/test_long_pages.py` (`make_library`), served by `server.py --port <n> --no-index`
and shown in a 1280×800 browser window (the screenshots are scaled down to the window's pane).

Steps, the same for both:

1. Search `tourniquet limb`. The book "Modern Shop Practice" is cited at section 6 (`*-1-results.jpg`).
2. Drop the `pages` table of the sections file under `derived/index/` (its `long` and `section` tables still read).
3. Click the kept "Section 6" link. The reader reads the details (`/api/doc`: 15 sections) and then section 6
   (`/api/page/book-machine-shop/6`), which now fails over to the whole page (`*-2-reader.jpg`).

- `before-*`: part 2 at 906eb1b. The reader shows "Section 6 of 15" and "No text on this page"; the API answered
  `{"page": 6, "pages": 1, "text": ""}`.
- `after-*`: with the fix. The API answers `{"page": 1, "pages": 1, "text": <the whole page>, "whole": true, "asked": 6}`.
  The reader says section 6 can't be opened on its own, shows the whole page's text (it holds the tourniquet passage),
  drops the section arrows, and links to the saved web page.

The regression test is `NeverInTheWay.test_a_section_link_opened_after_the_file_breaks`: it makes the reader's two
requests through the in-memory bridge (no port), with the table dropped between them, and with the search blocks garbled
(then the section's own text still reads and is shown).
