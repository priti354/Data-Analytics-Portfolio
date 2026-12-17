CREATE TABLE student_marks (
    student_id INT,
    name VARCHAR(50),
    math FLOAT,
    science FLOAT,
    english FLOAT,
    total FLOAT,
    average FLOAT,
    grade VARCHAR(10)
);

INSERT INTO student_marks VALUES
(101, 'Rahul', 85, 90, 78, 253, 84.33, 'B'),
(102, 'Priya', 92, 88, 95, 275, 91.67, 'A'),
(103, 'Amit', 45, 50, 0, 95, 31.67, 'Fail'),
(104, 'Sneha', 76, 82, 80, 238, 79.33, 'B'),
(105, 'Vikas', 0, 60, 65, 125, 41.67, 'Fail'),
(106, 'Neha', 88, 91, 89, 268, 89.33, 'A');

-- हर विषय का औसत (Subject-wise average)
SELECT ROUND(AVG(math)::numeric, 2) AS avg_math, 
       ROUND(AVG(science)::numeric, 2) AS avg_science, 
       ROUND(AVG(english)::numeric, 2) AS avg_english 
FROM student_marks;

-- टॉप करने वाले छात्र (Top-performing students)
SELECT name, total, average, grade 
FROM student_marks 
ORDER BY total DESC LIMIT 3;