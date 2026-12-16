# Employee Data Cleaning and Visualization

## Thiranex Data Science Internship – Task 1

### Project Overview
This project focuses on cleaning, processing, analyzing, and visualizing employee data using Python.

The main objective is to identify data quality issues and transform raw employee data into a clean and meaningful dataset.

### Dataset Information
The dataset contains employee information with the following columns:

- Name
- Age
- Salary
- Join_Date
- Department

### Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- GitHub

### Project Workflow

1. Loading the raw dataset.
2. Exploring the dataset.
3. Identifying missing values.
4. Handling missing data.
5. Removing exact duplicate records.
6. Detecting outliers using the IQR method.
7. Converting date columns.
8. Performing department-wise analysis.
9. Creating visualizations.
10. Exporting the cleaned dataset.

### Visualizations

- Missing Values Analysis
- Salary Outlier Detection
- Employee Count by Department
- Salary Distribution
- Age Distribution
- Department-wise Salary Analysis
- Employee Joining Year Analysis

### Project Structure

```text
thiranex-data-cleaning-visualization/
│
├── dataset/
│   ├── raw_data.csv
│   └── cleaned_data.csv
│
├── notebooks/
│   └── employee_data_analysis.py
│
├── visualizations/
│
├── README.md
└── requirements.txt
```

### How to Run

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the Python program:

```bash
python notebooks/employee_data_analysis.py
```

### Expected Outcomes

- Cleaned employee dataset.
- Missing value analysis.
- Duplicate detection.
- Outlier identification.
- Department-wise analysis.
- Data visualization charts.

### Conclusion

This project demonstrates the importance of data cleaning and exploratory data analysis in improving data quality and extracting meaningful insights.

**Developed as part of the Thiranex Data Science Internship.**
