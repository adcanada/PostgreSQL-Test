import psycopg2
import datetime

# boilerplate from https://stackoverflow.com/questions/67584821/using-data-from-pgadmin-with-a-python-script
conn = psycopg2.connect(
            host = "localhost",
            port = "5432",
            dbname = "COMP 3005 Assignment 3 Question 1",
            user = "postgres",
            password = "<REMOVED>")

db = conn.cursor()

def main():
    # start REPL
    while (True):
        print("Select an option:")
        print("1) Get all students")
        print("2) Add a student")
        print("3) Update a student's email")
        print("4) Delete a student")
        print("5) Exit")

        choice = input("> ")

        match choice:
            case "1":
                print( getAllStudents() )

            case "2":
                fname = input("(1/4) First Name: ")
                lname = input("(2/4) Last Name: ")
                email = input("(3/4) Email: ")
                rawdate = input("(4/4) Enrollment Date [YYYY-MM-DD]: ").split("-")
                try:
                    date = datetime.date(int(rawdate[0]), int(rawdate[1]), int(rawdate[2]))
                except:
                    print("Invalid date.\n")
                    continue

                addStudent(fname, lname, email, date)
                print("Student added successfully.\n")

            case "3":
                stuId = input("(1/2) Student ID: ")
                email = input("(2/2) New Email: ")
                updateStudentEmail(stuId, email)
                print(f"Student {stuId} updated successfully (if exists).\n")

            case "4":
                stuId = input("Student ID: ")
                deleteStudent(stuId)
                print(f"Student {stuId} deleted successfully.\n")

            case "5":
                break #exit REPL

            case _:
                print("Invalid choice.\n")

    #cleanup
    db.close()
    conn.close()


def getAllStudents():
    #run the query to get the students
    db.execute("SELECT * FROM students ORDER BY student_id")
    rows = db.fetchall()

    #construct result in a nice table for console printing
    output = " Student ID | First Name | Last Name |           Email           | Enrollment Date\n"
    
    for row in rows:
        output += f" {row[0]:<11}| {row[1]:11}| {row[2]:10}| {row[3]:26}| {row[4].isoformat()}\n"
    
    return output


def addStudent(fname, lname, email, date):
    #run the query for adding the student
    db.execute("INSERT INTO students (first_name, last_name, email, enrollment_date) \
                VALUES (%s, %s, %s, TO_DATE(%s, 'YYYY-MM-DD'))",
                (fname, lname, email, date.isoformat()) 
    )

    #send the changes
    conn.commit()
    return
    

def updateStudentEmail(stuId, email):
    #run the query for updating a student's email
    db.execute("UPDATE students SET email = %s WHERE student_id = %s", (email, stuId))

    #send the changes
    conn.commit()
    return


def deleteStudent(stuId):
    #run the query to remove the student
    db.execute("DELETE FROM students WHERE student_id = %s", (stuId))

    #send the changes
    conn.commit()
    return


main()
