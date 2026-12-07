# CS 416 Operating Systems Design: Study Guide

Study notes and practice for **Rutgers CS 416 (Operating Systems Design), Fall 2026**, made by a student while studying for the exams. If you're in the class, feel free to use it, share it, and open an issue if you spot a mistake.

> **Heads up:** this is unofficial, student-made material, not from the course staff. It may contain mistakes, so check anything important against the slides, the textbook (OSTEP), or Piazza. Lecture slides and exam material belong to the course staff.

## 🎯 Studying for the final? Start here

The final covers **Lecture 14 (paging) and Lectures 15 to 23**: paging and TLBs, smaller page tables, swapping and page faults, page replacement, file systems and inodes, directories and allocation, crash consistency and fsck, journaling, and log-structured file systems.

1. Open [`notebooks/00_Final_Exam_Start_Here.ipynb`](notebooks/00_Final_Exam_Start_Here.ipynb). It's the index: a topic map, which quiz questions go with which lecture, and a list of known slide errors.
2. Work through the lecture notebooks `L14` to `L23`. Each one ends with "Check yourself" questions.
3. Test yourself with [`notebooks/Final_Exam_Practice.ipynb`](notebooks/Final_Exam_Practice.ipynb) (Quizzes 7, 8 and 10, plus extra practice and small calculators for address translation and replacement policies).
4. Drill terms with the flashcards in [`notebooks/Vocabulary_L01-L23.ipynb`](notebooks/Vocabulary_L01-L23.ipynb).
5. Skim every quiz question and answer in [`exams/Quizzes.md`](exams/Quizzes.md). It reads fine right on GitHub.

Reviewing the first half instead? Use [`notebooks/00_Midterm_Exam_Start_Here.ipynb`](notebooks/00_Midterm_Exam_Start_Here.ipynb) (Lectures 1 to 14) and [`notebooks/Midterm_Practice.ipynb`](notebooks/Midterm_Practice.ipynb) (Quizzes 1 to 6).

## 📂 What's in here

| Folder | What you'll find |
|---|---|
| [`notebooks/`](notebooks/) | One Jupyter notebook per lecture, with exam-focused explanations, diagrams, worked examples, runnable code, and "Check yourself" questions. Also the two start-here indexes, the midterm and final practice notebooks, and the vocabulary flashcards. |
| [`lectures/`](lectures/) | The lecture slide PDFs. Each notebook links to its matching slides. |
| [`exams/`](exams/) | Every quiz question with answers and short explanations (`Quizzes.md`), and the sample midterm with its solution. |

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

## ▶️ Using the notebooks

**Just reading?** GitHub renders notebooks in the browser, so you can click any `.ipynb` file and read it without installing anything. Interactive bits (flashcards, calculators, C demos) need a running notebook.

**Running them locally:**

```sh
git clone https://github.com/oliolioxnfre/OSD-study.git
cd OSD-study
pip install notebook matplotlib
jupyter notebook notebooks/
```

VS Code with the Jupyter extension works too. A few cells compile and run small C programs, so you need `gcc` or `clang` installed (on macOS, `xcode-select --install`). Keep `osd_helpers.py` and `img/` next to the notebooks, since the notebooks load them.

## 🙌 Found a mistake?

Open an issue or a pull request. Corrections to the notes, and to the slide errors listed in the final index, are very welcome.

Good luck on the final! 🍀
