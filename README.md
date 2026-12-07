# CS 416 Operating Systems Design: study material

Study notes and practice material for Rutgers CS 416 (Operating Systems Design), Fall 2026.

| Folder | What's in it |
|---|---|
| `notebooks/` | One Jupyter notebook per lecture with exam-focused explanations, tables, runnable code and "Check yourself" questions. Start with `00_Start_Here.ipynb` (midterm, L1 to L14) or `00_Final_Exam_Start_Here.ipynb` (final: L14 paging, L15 to L23). Also `Midterm_Practice.ipynb` (Quizzes 1 to 6), `Final_Exam_Practice.ipynb` (Quizzes 7, 8 and 10) and `Vocabulary_L01-L23.ipynb`. |
| `lectures/` | Lecture slide PDFs the notebooks link to. |
| `exams/` | Sample midterm with solution, and quiz questions. |

## Running the notebooks

```sh
pip install notebook matplotlib
cd notebooks
jupyter notebook
```

Open them in VS Code with the Jupyter extension works too. Some cells compile small C programs, so you need `gcc` or `clang`.

These are student notes and may contain mistakes. Slides and exam material belong to the course staff.
