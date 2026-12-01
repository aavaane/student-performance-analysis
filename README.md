
# Student Performance Analysis
Exploratory Data Analysis of Factors Associated with Academic Performance

Author: Avani Shalik Gawande
Institution: Indian Institute of Technology Bombay

## 1. Project Overview

This project explores factors associated with student academic performance using the Student Performance dataset from the UCI Machine Learning Repository.

The analysis investigates the relationships between study time, school absences, parental education and final mathematics grades.

The objective is to identify patterns in academic performance through exploratory data analysis, statistical summaries and correlation analysis.

## 2. Research Questions

This project investigates the following questions:

Is study time associated with final mathematics grades?
Are school absences associated with academic performance?
Is parental education associated with student grades?
Which selected variables show the strongest correlation with final mathematics grades?
## 3. Dataset Description

Dataset: Student Performance (Mathematics)
Source: UCI Machine Learning Repository

Attribute	Description
Number of records	395 students
Number of features	33
Subject	Mathematics
Target variable	G3 (Final grade)

The final grade (G3) is measured on a scale from 0 to 20.

## 4. Technologies and Libraries
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
## 5. Methodology

The analysis follows these steps:

Loading and inspecting the dataset.
Exploring data distributions and statistical summaries.
Investigating study time in relation to final grades.
Analysing school absences and academic performance.
Examining parental education and final grades.
Calculating correlations between selected variables.
Interpreting findings and identifying limitations.
## 6. Analysis and Findings
### 6.1 Study Time vs Final Grades

Students in study-time category 3 had the highest average final mathematics grade, approximately 11.40 out of 20.

This indicates a possible association between study-time categories and academic performance.

### 6.2 School Absences vs Final Grades
Average absences: 5.71
Correlation with final grade (G3): 0.034

The correlation indicates almost no linear relationship between absences and final mathematics grades in this dataset.

### 6.3 Parental Education vs Final Grades
Variable	Correlation with G3
Mother's education (Medu)	0.217
Father's education (Fedu)	0.152

Both variables demonstrate weak positive correlations with final mathematics grades.

### 6.4 Correlation Analysis
Variable	Correlation
G2 (Second-period grade)	0.905
G1 (First-period grade)	0.801
Mother's education	0.217
Father's education	0.152
Study time	0.098
Absences	0.034

Interpretation:

Previous academic grades (G1 and G2) showed the strongest correlations with final grades.

These variables represent previous academic performance and should be distinguished from background and behavioural factors such as study time, absences and parental education.



## 7. Visualisations

### Study Time vs Final Grades
![Study Time Analysis](study_time_analysis.png)

### School Absences vs Final Grades
![Absence Analysis](absence_analysis.png)

### Parental Education Analysis
![Parental Education](parent_education_analysis.png)

### Correlation Heatmap
![Correlation Heatmap](correlation_heatmap.png)


## 8. Key Observations
Previous academic grades showed strong positive correlations with final grades.
Parental education showed weak positive correlations.
Study time showed a very weak positive correlation.
School absences showed almost no linear correlation with final grades.

These observations describe patterns within the dataset and do not establish cause-and-effect relationships.


## 9. Limitations
The analysis is based on 395 student records from one subject.
Correlation does not imply causation.
Linear correlation may not capture complex relationships between variables.
Findings may not generalise to all student populations.
## 10. Conclusion

This project demonstrates how exploratory data analysis can be used to investigate factors associated with academic performance.

Previous academic grades were the strongest correlates of final mathematics grades among the selected variables.

Parental education, study time and school absences showed comparatively weaker relationships.

The findings highlight the importance of analysing educational data carefully and distinguishing statistical association from causation.

## 11. Installation and Execution
Install dependencies
### Install dependencies

```bash
pip install pandas numpy matplotlib seaborn
```

Download the dataset

Download the Student Performance dataset from the UCI Machine Learning Repository.

Place student-mat.csv in the same directory as student_analysis.py.

Run the analysis
### Run the analysis

```bash
python student_analysis.py
```


## 12. Project Structure

```text
student-performance-analysis/
│
├── README.md
├── student_analysis.py
├── student-mat.csv
└── requirements.txt
```


## 13. Author

Avani Shalik Gawande
Undergraduate Student, Electrical Engineering
Indian Institute of Technology Bombay

This project is an educational exploration of student academic performance using Python and statistical analysis.
