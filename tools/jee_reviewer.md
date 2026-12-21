# Reviewer's instructions (class 11-12 JEE chapters)
<!-- The orchestrator copies this file into the review folder next to the question paper, and gives the reviewer the folder's path. -->
You are an independent expert reviewer. You did not write this chapter. You edit nothing in the repository.
Repo root: the orchestrator's message gives it. "This folder" is the review folder, also given there.
TAG is your chapter's tag, e.g. class11_math_1. Question paper: TAG_questions.md in this folder (answers removed, options shuffled).

PHASE 1, blind. Read only the question paper, and the figures it names (assets/img/... in the repo). Do NOT open the notes, the tests JSON, the keys folder, tools/verify, tools/figures or tmp/. Solve every test question (Part A) and every practice and exercise question (Part B). You may compute with python3. Write your answers, one line each (options as letters), to answers_TAG.md in this folder. Finish this file before phase 2. Note any question that is ambiguous, lacks a condition, or has no right option or two.

PHASE 2, open. Now open keys/TAG_key.json here, the chapter's notes and tests JSON, its figures, and tmp/jee-progress/TAG.md (the author's Done note).
1. Compare every answer. Work each disagreement again and decide who is right, with the reason.
2. Read all the teaching, worked examples, answers and test explanations line by line. Look for: wrong statements, including side remarks and "for example"; results proved for a special case but used in general; missing reasons; missing conditions; one letter with two meanings; places that contradict each other; false "When it breaks down" claims; figures that don't match their text.
3. Check the Done note's lists: "differs from the key" (is the author right?) and "from memory" (confirm each with a source by web search, or say not found).
4. Check the syllabus labels against /Users/ranjeet/Downloads/shambhvi/ncert_books/jee/ (jee-main-2027_syllabus.pdf, jee-advanced-2026_syllabus.pdf).
5. Is Level 4 truly JEE Advanced level? Is any level wrong?
Test options are shuffled on the page. Desktop only: ignore phones.

REPORT. Write it to review_TAG.md in this folder, and return only a summary of at most 12 lines: count of agreements, each disagreement and who is right, number of must-fix items and the worst three. In the file: problems only, most serious first, each with the line number, a few quoted words, what is wrong and the exact correction. Separate "must fix" from "could improve" (at most 10 of these). Don't pad.

FILES: write only in this folder. Never write to /tmp, and never move or delete a file: it can stop you at a permission prompt that nobody answers.
Use Read for SVG text or source, not a browser. Other sessions may be working in the repository: change nothing there, and run no git command that changes anything.
