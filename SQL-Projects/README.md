# Employee Management Database \| SQL Data Analysis Project

## Project Overview

This project demonstrates SQL skills through an Employee Management
Database built using MySQL. It creates and populates relational tables
for employees and departments, then uses SQL queries to explore employee
information, salaries, departmental performance, and reporting
relationships.

The project includes 30 analysis questions, progressing from basic data
retrieval to advanced SQL concepts.

## Database Structure

The database is named `employee_management` and contains two tables:

### 1. Departments

Stores department information.

  Column              Description
  ------------------- -----------------------------------------
  `department_id`     Primary key identifying each department
  `department_name`   Unique department name
  `location`          Department location

### 2. Employees

Stores employee details and reporting relationships.

  -----------------------------------------------------------------------
  Column                              Description
  ----------------------------------- -----------------------------------
  `employee_id`                       Primary key identifying each
                                      employee

  `employee_name`                     Employee name

  `age`                               Employee age

  `gender`                            Employee gender

  `salary`                            Employee salary

  `joining_date`                      Employee joining date

  `department_id`                     Foreign key referencing
                                      `Departments`

  `manager_id`                        Self-referencing foreign key to the
                                      employee's manager

  `email`                             Unique employee email address
  -----------------------------------------------------------------------

The sample dataset contains 4 departments and 12 employees.

## SQL Concepts Covered

The 30 queries demonstrate:

-   `SELECT` and column selection
-   Filtering with `WHERE`
-   Comparison operators and `BETWEEN`
-   `IN`, `LIKE`, and `IS NOT NULL`
-   Sorting with `ORDER BY` and limiting results with `LIMIT`
-   Aggregate functions: `COUNT()`, `SUM()`, `MIN()`, `MAX()`, and
    `AVG()`
-   Grouping with `GROUP BY` and filtering groups with `HAVING`
-   Logical operators: `AND` and `OR`
-   `INNER JOIN`, `LEFT JOIN`, `RIGHT JOIN`, and `SELF JOIN`
-   Combining results with `UNION` and `UNION ALL`
-   Subqueries
-   Conditional logic with `CASE`
-   String functions: `UPPER()` and `SUBSTRING_INDEX()`
-   Date calculations with `DATEDIFF()` and `CURDATE()`
-   Window functions: `RANK()` and `DENSE_RANK()`
-   Common Table Expressions (CTEs) using `WITH`
-   Optional data modification examples using `UPDATE` and `DELETE`

## Business Questions Explored

Examples of questions answered by the SQL queries include:

1.  How many employees are in the company?
2.  Which employees earn more than a specified salary?
3.  What are the minimum, maximum, and average salaries?
4.  What is the total salary expense?
5.  How many employees work in each department?
6.  Which departments have an average salary above 60,000?
7.  Who are the five highest-paid employees?
8.  How can employees be matched with their department names?
9.  Who reports to each manager?
10. Who is the highest-paid employee in each department?

## Tools and Technologies

-   **Database:** MySQL
-   **Language:** SQL
-   **Project format:** `.sql` script

## How to Run the Project

1.  Install and open MySQL Workbench or another MySQL-compatible SQL
    client.
2.  Open the project `.sql` file.
3.  Execute the script to create the database, tables, and sample
    records.
4.  Run the analysis queries to explore the data.
5.  Review the result grids to understand the outputs.

**Note:** The script uses MySQL-specific syntax such as
`CREATE DATABASE IF NOT EXISTS`, `LIMIT`, `SUBSTRING_INDEX()`, and
`CURDATE()`.

The `UPDATE` and `DELETE` examples are commented out in the script. They
are optional practice statements; run them only after completing the
analysis queries. They modify or remove sample records.

## Project Objective

The objective of this project is to practise SQL from foundational
querying through advanced analysis techniques and demonstrate how
relational data can be queried to answer common employee and business
questions.

------------------------------------------------------------------------

**Created as part of my Data Analyst portfolio to demonstrate practical
SQL querying and data analysis skills.**
