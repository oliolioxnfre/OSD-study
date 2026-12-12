# CS 416 Operating Systems Design: Study Guide

Study notes and practice for **Rutgers CS 416 (Operating Systems Design), Fall 2026**, made by a student while studying for the exams. If you're in the class, feel free to use it, share it, and open an issue if you spot a mistake.

> **Heads up:** this is unofficial, student-made material, not from the course staff. It may contain mistakes, so check anything important against the slides, the textbook (OSTEP), or Piazza. Lecture slides and exam material belong to the course staff.

## Studying for the final? Start here

The final (Monday, December 21) covers **Lecture 14 (paging) and Lectures 15 to 24**: paging and TLBs, smaller page tables, swapping and page faults, page replacement, file systems and inodes, directories and allocation, crash consistency and fsck, journaling, log-structured file systems, and flash SSDs.

1. Open [`notebooks/00_Final_Exam_Start_Here.ipynb`](notebooks/00_Final_Exam_Start_Here.ipynb). It's the index: topics ranked by final weight, a day-by-day study plan, which quiz and sample-final questions go with which lecture, and a list of known slide and answer-key errors.
2. Work through [`L14`](notebooks/midterm-L01-L14/L14_Segmentation_and_Paging.ipynb) and the lecture notebooks in [`notebooks/final-L15-L23/`](notebooks/final-L15-L23). Each one ends with "Check yourself" questions.
3. Test yourself with [`Final_Exam_Practice.ipynb`](notebooks/practice/Final_Exam_Practice.ipynb) (Quizzes 7 to 11, each with a practice version, the whole sample final with worked solutions and corrections to its key, practice quizzes for the lectures no quiz covered, and small calculators to check your work).
4. Drill terms with the flashcards in [`Vocabulary_L01-L23.ipynb`](notebooks/practice/Vocabulary_L01-L23.ipynb).
5. Skim every quiz question and answer in [`exams/Quizzes.md`](exams/Quizzes.md). It reads fine right on GitHub.

Reviewing the first half instead? Use [`notebooks/00_Midterm_Exam_Start_Here.ipynb`](notebooks/00_Midterm_Exam_Start_Here.ipynb) (Lectures 1 to 14) and [`Midterm_Practice.ipynb`](notebooks/practice/Midterm_Practice.ipynb) (Quizzes 1 to 6).

## What's in here

| Folder | What you'll find |
|---|---|
| [`notebooks/`](notebooks) | Jupyter notebooks with exam-focused explanations, diagrams, worked examples, runnable code, and "Check yourself" questions (layout below). |
| [`lectures/`](lectures) | The lecture slide PDFs (plus `Finals.pdf`, the final review lecture). Each notebook links to its matching slides. |
| [`exams/`](exams) | Every quiz question with answers and short explanations (`Quizzes.md`), the sample midterm with its solution, this term's midterm with answers, and the sample final with its solution. |

### Inside `notebooks/`

```
notebooks/
├── 00_Midterm_Exam_Start_Here.ipynb   index for Lectures 1 to 14
├── 00_Final_Exam_Start_Here.ipynb     index for the final (L14 paging, L15 to L24)
├── midterm-L01-L14/                   one notebook per lecture, L01 to L14
├── final-L15-L23/                     one notebook per lecture, L15 to L24
├── practice/                          Midterm_Practice, Final_Exam_Practice, Vocabulary flashcards
├── img/                               diagrams used by the notebooks
└── osd_helpers.py                     helper for the runnable C examples
```

### Lecture notebooks

| # | Topic | # | Topic |
|---|---|---|---|
| L01 | Introduction and course overview | L12-13 | Memory virtualization, base and bounds |
| L02 | The three easy pieces | L14 | Segmentation and paging |
| L03 | Processes and limited direct execution | L15 | Paging and TLBs |
| L04-05 | Context switches and process creation | L16 | Smaller page tables |
| L06 | Scheduling: FIFO, SJF, STCF, RR, MLFQ | L17 | Swapping and page faults |
| L07 | Proportional share and multicore | L18 | Page replacement policies |
| L08 | Multicore scheduling, intro to concurrency | L19 | File systems and inodes |
| L09 | Threads, races and locks | L20 | Directories, file operations, allocation |
| L10 | Implementing locks | L21 | Crash consistency and fsck |
| L11 | Condition variables and semaphores | L22 | Journaling |
| | | L23 | Log-structured file system |
| | | L24 | Flash-based SSDs |

## Using the notebooks

**Just reading?** GitHub renders notebooks in the browser, so you can click any `.ipynb` file and read it without installing anything. Interactive bits (flashcards, calculators, C demos) need a running notebook.

**Running them locally:**

```sh
git clone https://github.com/oliolioxnfre/OSD-study.git
cd OSD-study
pip install notebook matplotlib
jupyter notebook notebooks/
```

VS Code with the Jupyter extension works too. A few cells compile and run small C programs, so you need `gcc` or `clang` installed (on macOS, `xcode-select --install`). Keep the folder layout as is: the notebooks load `img/` and `osd_helpers.py` from `notebooks/` and link to the slides in `lectures/`.

## Found a mistake?

Open an issue or a pull request. Corrections to the notes, and to the slide errors listed in the final index, are very welcome.

Good luck on the final! 
