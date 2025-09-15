import mysql.connector
from tabulate import tabulate
con=mysql.connector.connect(
    user="root",
    password="Shamil@1211",
    host="localhost",
    port="3306",
    database='db1'
)
cursor=con.cursor()
# s = "SHOW DATABASES"
# cursor.execute(s)
# for i in cursor.fetchall():
#     print(i[0])

def addlog(date, work, leisure):
    q="INSERT INTO daily_logs (log_date, work_hours, leisure_hours) VALUES (%s, %s, %s)"
    value=(date,work,leisure)
    cursor.execute(q, value)
    con.commit()
    print("✅ Log added successfully!")

def viewlog():
    cursor.execute("SELECT * FROM daily_logs")
    rows = cursor.fetchall()
    headers = ["ID", "Date", "Work Hours", "Leisure Hours"]
    print("\n--- Daily Logs ---")
    print(tabulate(rows, headers=headers, tablefmt="fancy_grid"))

def updatelog(id,date,work,leisure):
    q="UPDATE daily_logs SET log_date=%s, work_hours=%s, leisure_hours=%s WHERE id=%s"
    value=(date,work,leisure,id)
    cursor.execute(q, value)
    con.commit()
    print("✅ Log updated successfully!")

def deletelog(id):
    q="DELETE from daily_logs WHERE id=%s"
    value=(id,)
    cursor.execute(q,value)
    con.commit()
    print("✅ Log deleted successfully!")
def analyse():
    cursor.execute("SELECT SUM(work_hours), SUM(leisure_hours) FROM daily_logs")
    result=cursor.fetchone()
    total_work,total_leisure=result 
    total_time=total_work+total_leisure

    # average
    cursor.execute("SELECT AVG(work_hours), AVG(leisure_hours) FROM daily_logs")
    avg_work, avg_leisure = cursor.fetchone()

    # most work and liesure days
    cursor.execute("SELECT log_date, work_hours FROM daily_logs ORDER BY work_hours DESC LIMIT 1")
    max_work = cursor.fetchone()
    cursor.execute("SELECT log_date, leisure_hours FROM daily_logs ORDER BY leisure_hours DESC LIMIT 1")
    max_leisure = cursor.fetchone()

    if total_time > 0:
        work_pct=(total_work / total_time) * 100
        leisure_pct=(total_leisure / total_time) *100

    print("\n--- Time Investment Summary ---")
    print(f"Total Work Hours: {total_work}")
    print(f"Total Leisure Hours: {total_leisure}")

    # average
    print(f"\n📊 Average Work Hours per Day: {avg_work:.1f}")
    print(f"📊 Average Leisure Hours per Day: {avg_leisure:.1f}")

    # most work and liesure days
    print(f"\n💪 Most Work Done on: {max_work[0]} ({max_work[1]} hrs)")
    print(f"🎉 Most Leisure Enjoyed on: {max_leisure[0]} ({max_leisure[1]} hrs)")
    
    # percentage
    print(f"📊 Work Time: {work_pct:.1f}% | 🎯 Leisure Time: {leisure_pct:.1f}%")

    if work_pct > leisure_pct:
        print("\n ⚠️ Warning: Most of your time is spent working. Consider more leisure for balance! ")
    elif leisure_pct > work_pct:
         print("\n 🎉 Great! You are enjoying more leisure. Ensure work tasks are not neglected! ")
    else:
        print("\n ⚖️ Perfect balance between work and leisure! ")

        

while True:
     print("\n===== Work vs Leisure Hours Tracker =====")
     print("1. Add Log")
     print("2. View Logs")
     print("3. Update Log")
     print("4. Delete Log")
     print("5. Analyze Data")
     print("6. Exit")

     choice = int(input("Enter choice: "))

     if choice == 1:
         date=input("Enter date (YYYY-MM-DD): ")
         work = int(input("Enter work hours: "))
         leisure = int(input("Enter leisure hours: "))
         addlog(date, work, leisure)
     elif choice == 2:
         viewlog()
     elif choice == 3:
         id=int(input('Enter id to update: '))
         date=input("Enter new date (YYYY-MM-DD): ")
         work = int(input("Enter new work hours: "))
         leisure = int(input("Enter new leisure hours: "))
         updatelog(id,date,work,leisure)
     elif choice == 4:
         id=int(input('Enter id to Delete: '))
         deletelog(id)
     elif choice == 5:
         analyse()
     elif choice == 6:
         print('Exiting....')
         cursor.close()   
         con.close()   
         break
     else:
         print('Invalid Choice')   
             
