import pymysql

class patient:
    def insert_record(self, patientID, patient_name, age, disease, doctor_name, phone_number):
        try:
            con = pymysql.connect(
                host="mysql-gaurav-hirulkargaurav348-6e84.h.aivencloud.com" ,port=26168,user="avnadmin", password="AVNS_liKX8-67OO77oJC7wH4", database="carepoint"
            )

            curs = con.cursor()

            query = """
            INSERT INTO patient
            (patientID, patient_name, age, disease, doctor_name, phone_number)VALUES (%s, %s, %s, %s, %s, %s)
            """

            curs.execute(query, (patientID,patient_name, age, disease, doctor_name, phone_number))
            con.commit()
            con.close()
            return True
        except Exception as e:

            print("Error in adding patient:", e)

            return False



    def update_record(self, patientID, patient_name, age, disease, doctor_name, phone_number):

        try:

            con = pymysql.connect(
                host="mysql-gaurav-hirulkargaurav348-6e84.h.aivencloud.com" ,port=26168,user="avnadmin", password="AVNS_liKX8-67OO77oJC7wH4", database="carepoint"
            )

            curs = con.cursor()

            query = """
            UPDATE patient
            SET patient_name=%s,age=%s,disease=%s,doctor_name=%s,phone_number=%sWHERE patientID=%s
            """

            curs.execute(query, (patient_name,age,disease,doctor_name,phone_number,patientID))
            con.commit()
            con.close()
            return True
        except Exception as e:
            print("Error in updating patient:", e)
            return False



    def delete_record(self, patientID):

        try:

            con = pymysql.connect(
                host="mysql-gaurav-hirulkargaurav348-6e84.h.aivencloud.com" ,port=26168,user="avnadmin", password="AVNS_liKX8-67OO77oJC7wH4", database="carepoint"
            )

            curs = con.cursor()

            query = "DELETE FROM patient WHERE patientID=%s"
            rows = curs.execute(query, (patientID,))
            con.commit()
            con.close()
            if rows > 0:
                return True
            else:
                return False
        except Exception as e:

            print("Error in deleting patient:", e)

            return False



    def select_all(self):

        try:

            con = pymysql.connect(
                host="mysql-gaurav-hirulkargaurav348-6e84.h.aivencloud.com" ,port=26168,user="avnadmin", password="AVNS_liKX8-67OO77oJC7wH4", database="carepoint"
            )
            curs = con.cursor()
            query = "SELECT * FROM patient"
            curs.execute(query)
            result = curs.fetchall()
            con.close()
            return result
        except Exception as e:
            print("Error in fetching patients:", e)
            return None
    

    def signup_page(self,username,email,password):
        try:
             con = pymysql.connect(
                host="mysql-gaurav-hirulkargaurav348-6e84.h.aivencloud.com" ,port=26168,user="avnadmin", password="AVNS_liKX8-67OO77oJC7wH4", database="carepoint"
                 )
             curs = con.cursor()
             qr="""insert into login(email,name,password) values(%s,%s,%s)"""
             curs.execute(qr,(email,username,password))
             con.commit()
             con.close()
             return True
        except Exception as  e:
            print(e)
            return None
    def login_user(self,username,password):
        try:
            con = pymysql.connect(
                host="mysql-gaurav-hirulkargaurav348-6e84.h.aivencloud.com" ,port=26168,user="avnadmin", password="AVNS_liKX8-67OO77oJC7wH4", database="carepoint"
                 )
            curs = con.cursor()
            curs.execute(f"select * from login where email='{username}' and password='{password}' ")
            user=curs.fetchone()
            data=user[1]
            if data:
             return data 
            else:
                return False
        
            con.close()

        except Exception as e:
            print(e)
            return False

            
