--reset
DROP TABLE IF EXISTS students;

--create table
CREATE TABLE students (
	student_id		serial,
	first_name		text NOT NULL,
	last_name		text NOT NULL,
	email			text UNIQUE NOT NULL,
	enrollment_date	date,
	PRIMARY KEY (student_id)
);

--insert data [from assignment spec]
INSERT INTO students (first_name, last_name, email, enrollment_date) VALUES
('John', 'Doe',   'john.doe@example.com',   '2023-09-01'),
('Jane', 'Smith', 'jane.smith@example.com', '2023-09-01'),
('Jim',  'Beam',  'jim.beam@example.com',   '2023-09-02');