import mysql.connector
from dotenv import load_dotenv
import os

load_dotenv()

# Connect to the MySQL database
def connect_to_database():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME", "hospital")
    )


def create_tables():
    # Connect to the MySQL server
    conn = connect_to_database()
    cursor = conn.cursor()

    
    # Create the doctor table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS doctor (
        doctor_id INT  PRIMARY KEY,
        name VARCHAR(100) NOT NULL,
        specialty VARCHAR(100),
        password VARCHAR(255) NOT NULL
    )
    """)

    # Create the patient table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS patients (
        id INT PRIMARY KEY,
        name VARCHAR(100) NOT NULL,
        age INT NOT NULL,
        gender CHAR(1) CHECK (gender IN ('M', 'F')),
        disease VARCHAR(255)
    )
    """)

    # Create the staff table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS staff (
        id INT PRIMARY KEY,
        name VARCHAR(100) NOT NULL,
        position VARCHAR(100),
        department VARCHAR(100)
    )
    """)

    # Create the admin table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS admin (
        id INT  PRIMARY KEY,
        username VARCHAR(50) NOT NULL UNIQUE,
        password VARCHAR(255) NOT NULL
    )
    """)

    # Create the appointment table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS appointment ( 
        appointment_id INT AUTO_INCREMENT PRIMARY KEY,
        patientname varchar(100),
        patient_id INT NOT NULL,
        doctor_id int  NOT NULL,
        appointment_date date NOT NULL,
        appointment_time time not null,
        FOREIGN KEY (patient_id) REFERENCES patients(id),
        FOREIGN KEY (doctor_id) REFERENCES doctor(doctor_id)
    )
    """)

    # Create the password table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS password (
        username varchar(100)  PRIMARY KEY,
        password varchar(100) NOT NULL
    )
    """)
    print("Tables created successfully.")

    cursor.close()
    conn.close()


# Function to add a new patient
def add_patient():
    conn = connect_to_database()
    cursor = conn.cursor()
    try:
        i=int(input("Enter patient's id :"))
        name = input("Enter patient's name: ")
        try:
            age = int(input("Enter patient's age: "))
        except ValueError:
            print("Invalid age!")
            return
        gender = input("Enter patient's gender (M/F): ")
        disease = input("Enter patient's disease: ")

        query = "INSERT INTO patients (id,name, age, gender, disease) VALUES (%s,%s, %s, %s, %s)"
        cursor.execute(query, (i,name, age, gender, disease))
        conn.commit()

        print("Patient added successfully.")
    except mysql.connector.Error as err:
        print("Database error:", err)

    except ValueError:
        print("Invalid input!")

    finally:
        cursor.close()
        conn.close()

# Function to add a new staff member
def add_staff():
    conn = connect_to_database()
    cursor = conn.cursor()
    try:
        i=int(input("Enter staff's id :"))
        name = input("Enter staff name: ")
        position = input("Enter staff position: ")
        department = input("Enter staff department: ")

        query = "INSERT INTO staff (id,name, position, department) VALUES (%s,%s, %s, %s)"
        cursor.execute(query, (i,name, position, department))
        conn.commit()

        print("Staff member added successfully.")
    except ValueError:
        print("Invalid input!")
    except mysql.connector.Error as err:  
        print("Database error:", err)
    finally:
        cursor.close()
        conn.close()

# Function to view all patient records
def view_patient_record():
    conn = connect_to_database()
    cursor = conn.cursor()
    query = "SELECT * FROM patients"
    cursor.execute(query)
    results = cursor.fetchall()

    for row in results:
        print(f"ID: {row[0]}, Name: {row[1]}, Age: {row[2]}, Gender: {row[3]}, Disease: {row[4]}")

    cursor.close()
    conn.close()

# Function to view all staff records
def view_staff_record():
    conn = connect_to_database()
    cursor = conn.cursor()
    query = "SELECT * FROM staff"
    cursor.execute(query)
    results = cursor.fetchall()

    for row in results:
        print(f"ID: {row[0]}, Name: {row[1]}, Position: {row[2]}, Department: {row[3]}")

    cursor.close()
    conn.close()


# Function to remove a patient
def remove_patient(patient_id):
    conn = connect_to_database()
    cursor = conn.cursor()
    try:
        query = "DELETE FROM patients WHERE id = %s"
        cursor.execute(query, (patient_id,))
        conn.commit()

        print("Patient removed successfully.")
    except ValueError:
        print("Invalid input!")
    except mysql.connector.Error as err:  
        print("Database error:", err)
    finally:
        cursor.close()
        conn.close()

# Function to remove a staff member
def remove_staff(staff_id):
    conn = connect_to_database()
    cursor = conn.cursor()
    try:
        query = "DELETE FROM staff WHERE id = %s"
        cursor.execute(query, (staff_id,))
        conn.commit()

        print("Staff member removed successfully.")
    except ValueError:
        print("Invalid input!")
    except mysql.connector.Error as err:  
        print("Database error:", err)
    finally:    
        cursor.close()
        conn.close()

# Function to update patient information
def update_patient_info(patient_id):
    conn = connect_to_database()
    cursor = conn.cursor()
    try:
        check_query = "SELECT * FROM patients WHERE patient_id = %s"
        cursor.execute(check_query, (patient_id,))
        result = cursor.fetchone()
    
        if result is None:
            print("Error: Patient with ID {patient_id} does not exist!")
            return
    
        else:
            name = input("Enter name : ")
            age = input("Enter age : ")
            gender = input("Enter gender : ")
            disease = input("Enter disease: ")
            data=(name, age, gender, disease, patient_id)
            query = "UPDATE patients SET name = %s, age = %s, gender = %s, disease = %s WHERE id = %s"
            cursor.execute(query, data)
            conn.commit()

            print("Patient information updated successfully.")
    except ValueError:
        print("Invalid input!")
    except mysql.connector.Error as err:  
        print("Database error:", err)
    finally:
        cursor.close()
        conn.close()

# Function to update staff information
def update_staff_info(staff_id):
    conn = connect_to_database()
    cursor = conn.cursor()
    try:
        check_query = "SELECT * FROM staff WHERE stafft_id = %s"
        cursor.execute(check_query, (staff_id,))
        result = cursor.fetchone()
        if result is None:
            print("Error: Patient with ID {patient_id} does not exist!")
            return
        else:
            name = input("Enter name : ")
            position = input("Enter position : ")
            department = input("Enter department : ")

            query = "UPDATE staff SET name = %s, position = %s, department = %s WHERE id = %s"
            cursor.execute(query, (name, position, department, staff_id))
            conn.commit()
            print("Staff information updated successfully.")
    except ValueError:
        print("Invalid input!")
    except mysql.connector.Error as err:  
        print("Database error:", err)
    finally:
        cursor.close()
        conn.close()

# Function to add a new doctor
def add_doctor():
    conn = connect_to_database()
    cursor = conn.cursor()
    try:
        i=int(input('Enter doctor id:'))
        name = input("Enter doctor's name: ")
        specialty = input("Enter doctor's specialty: ")
        password=input("Enter doctor's password: ")

        query = "INSERT INTO doctor (doctor_id,name, specialty,password) VALUES (%s,%s,%s,%s)"
        cursor.execute(query, (i,name, specialty,password))
        conn.commit()

        print("Doctor added successfully.")
    except ValueError:
        print("Invalid input!")
    except mysql.connector.Error as err:  
        print("Database error:", err)
    finally:
        cursor.close()
        conn.close()

# Function to remove a doctor
def remove_doctor(doctor_id):
    conn = connect_to_database()
    cursor = conn.cursor()
    try:
        query = "DELETE FROM doctor WHERE doctor_id = %s"
        cursor.execute(query, (doctor_id,))
        conn.commit()

        print("Doctor removed successfully.")
    except ValueError:
        print("Invalid input!")
    except mysql.connector.Error as err:  
        print("Database error:", err)
    finally:
        cursor.close()
        conn.close()


    
# Patient Functions
def book_appointment():
    conn = connect_to_database()
    cursor = conn.cursor()
    try:
        patient_id = int(input("Enter your Patient ID: "))
        doctor_id = int(input("Enter the doctor ID for the appointment: "))
        appointment_date = input("Enter the appointment date (YYYY-MM-DD): ")
        appointment_time = input("Enter the appointment time (HH:MM): ")

        query = "INSERT INTO appointment (patient_id, doctor_id, appointment_date, appointment_time) VALUES (%s, %s, %s, %s)"
        cursor.execute(query, (patient_id, doctor_id, appointment_date, appointment_time))
        conn.commit()

        print("Appointment booked successfully.")
    except ValueError:
        print("Invalid input!")
    except mysql.connector.Error as err:  
        print("Database error:", err)
    finally:
        cursor.close()
        conn.close()

def find_doctor():
    conn = connect_to_database()
    cursor = conn.cursor()
    
    specialty = input("Enter the specialty you are looking for: ")

    query = "SELECT * FROM doctor WHERE specialty LIKE %s"
    cursor.execute(query, (f"%{specialty}%",))
    results = cursor.fetchall()

    if results:
        for row in results:
            print(f"ID: {row[0]}, Name: {row[1]}, Specialty: {row[2]}")
    else:
        print("No doctors found with that specialty.")
    cursor.close()
    conn.close()


def view_doctor_profile():
    conn = connect_to_database()
    cursor = conn.cursor()
    try:
        doctor_id = int(input("Enter the doctor ID to view profile: "))

        query = "SELECT * FROM doctor WHERE doctor_id = %s"
        cursor.execute(query, (doctor_id,))
        result = cursor.fetchone()

        if result:
            print(f"ID: {result[0]}, Name: {result[1]}, Specialty: {result[2]}")
        else:
            print("Doctor not found.")
    except ValueError:
        print("Invalid input!")
    except mysql.connector.Error as err:  
        print("Database error:", err)
    finally:
        cursor.close()
        conn.close()

    
# Doctor Functions
def doctor_login():
    conn = connect_to_database()
    cursor = conn.cursor()
    try:
        doctor_id = int(input("Enter your doctor ID: "))
        password = input("Enter your password: ")

        query = "SELECT * FROM doctor WHERE doctor_id = %s AND password = %s"
        cursor.execute(query, (doctor_id, password))
        result = cursor.fetchone()

        if result:
            print("Login successful.")
        else:
            print("Invalid ID or password.")
    except ValueError:
        print("Invalid input!")
    except mysql.connector.Error as err:  
        print("Database error:", err)
    finally:
        cursor.close()
        conn.close()

    
def apply_job():
    conn = connect_to_database()
    cursor = conn.cursor()
    try:
        doctor_id=int(input('Enter doctor id: '))
        name = input("Enter your name: ")
        specialty = input("Enter your specialty: ")
        password = input("Create a password: ")

        query = "INSERT INTO doctor (doctor_id,name, specialty, password) VALUES (%s,%s, %s, %s)"
        cursor.execute(query, (doctor_id,name, specialty, password))
        conn.commit()

        print("Job application submitted successfully.")
    except ValueError:
        print("Invalid input!")
    except mysql.connector.Error as err:  
        print("Database error:", err)
    finally:
        cursor.close()
        conn.close()
   
def view_appointments():
    conn = connect_to_database()
    cursor = conn.cursor()
    try:
        doctor_id = int(input("Enter your doctor ID: "))

        query = "SELECT * FROM appointment WHERE doctor_id = %s"
        cursor.execute(query, (doctor_id,))
        results = cursor.fetchall()
        if results:
            print(f"\nAppointments for Doctor ID {doctor_id} ")
            for row in results:
                print(f"Appointment ID: {row[0]} | Patient ID: {row[1]} | Date: {row[3]} | Time: {row[4]}")
        else:
            print("No appointments found.")

    except ValueError:
        print("Invalid input!")
    except mysql.connector.Error as err:  
        print("Database error:", err)
    finally:    
        cursor.close()
        conn.close()

    
# Main function to run the program
def main():
    create_tables()
    ch='y'
    while ch=='y':
        print("\nHospital Management System")
        print("1. Admin ")
        print("2. Patient")
        print("3. Doctor")
        choice=int(input('Enter your choice: '))
        if choice == 1:
            print("1. Add Patient")
            print("2. Add Staff")
            print("3. View Patient Record")
            print("4. View staff Record")
            print("5. Remove Staff")
            print("6. Update Patient information")
            print("7. Update staff information")
            print("8. Add Doctor")
            print("9. Remove Doctor")
            choice=int(input('Enter your choice: '))
            if choice == 1:
                add_patient()
            elif choice == 2:
                add_staff()
            elif choice == 3:
                view_patient_record()
            elif choice == 4:
                view_staff_record()
            elif choice == 5:
                a=int(input('Enter staff id: '))
                remove_staff(a)
            elif choice == 6:
                a=int(input('Enter patient id: '))
                update_patient_info(a)
            elif choice == 7:
                a=int(input('Enter staff id: '))
                update_staff_info(a)
            elif choice == 8:
                add_doctor()
            elif choice == 9:
                a=int(input('Enter doctor id: '))
                remove_doctor(a)
           
            

        elif choice == 2:
            print("1. Book Appointmnet")
            print("2. Find Doctor")
            print("3. View Doctor Profile")
            choice=int(input('Enter your choice: '))
            if choice == 1:
                book_appointment()
            elif choice == 2:
                find_doctor()
            elif choice == 3:
                view_doctor_profile()

        elif choice == 3:
            print("1. Login")
            print("2. Apply Job")
            print("3. View Appointment")
            choice=int(input('Enter your choice: '))
        
            if choice == 1:
                doctor_login()
            elif choice == 2:
                apply_job()
            elif choice == 3:
                view_appointments()
        ch=input('Do you want to run the program again? : ')

main()
