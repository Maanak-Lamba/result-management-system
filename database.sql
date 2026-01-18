-- Create database
CREATE DATABASE IF NOT EXISTS school;

-- Use database
USE school;

-- Create table
CREATE TABLE IF NOT EXISTS student_reportfinal (
    Name VARCHAR(50),
    Class INT,
    RollNo INT PRIMARY KEY,
    Maths INT,
    English INT,
    Science INT,
    Computer_Sc INT
);
