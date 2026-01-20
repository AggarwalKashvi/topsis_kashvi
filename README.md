# TOPSIS – Technique for Order Preference by Similarity to Ideal Solution

This repository contains a complete implementation of the **TOPSIS** multi-criteria decision-making method.  
It includes:
- A **Python command-line tool**
- A **PyPI package**
- A **Flask-based web service** that emails the result file to the user

---

## Features

- Command-line TOPSIS implementation with input validation
- Published PyPI package: `topsis_kashvi_102303564`
- Web interface for uploading CSV files
- Email delivery of TOPSIS result file
- Simple, academic-friendly design

---

## Project Structure

topsis_kashvi/
├── topsis/
│ ├── init.py
│ └── topsis.py
├── web_topsis/
│ ├── app.py
│ ├── requirements.txt
│ └── templates/
│ ├── index.html
│ └── success.html
├── setup.py
├── pyproject.toml
├── LICENSE
└── README.md

---


## Result Table 

The output CSV file contains:

| Column Name     | Description                                  |
|-----------------|----------------------------------------------|
| Alternative     | Name of the alternative                      |
| Criteria Columns| Original input values                        |
| Topsis Score   | Relative closeness score (0–1)               |
| Rank           | Final ranking (1 = best alternative)         |

Example:
Alternative,Cost,Quality,Delivery,Topsis Score,Rank
A,250,8,9,0.67,2
B,300,7,8,0.45,3
C,200,9,6,0.82,1

---
## Topsis Web Service
<img width="450" height="411" alt="image" src="https://github.com/user-attachments/assets/07589836-8b4f-4b48-9e39-0a773b7463da" />



---
## License

MIT License
© 2026 Kashvi Aggarwal
