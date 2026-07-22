# Importing all packages
from tkinter import *
from tkinter.ttk import *
from tkinter import messagebox
from PIL import Image
import os
from dotenv import load_dotenv

import mysql.connector
from tkinter.filedialog import askopenfilename, asksaveasfilename
import mysql.connector as sk
from model import *
from pdf_report import generate_pdf_report
#from send_sms import *
print('GUI SYSTEM STARTED...')
#---------------------------------------------------------------------------------

def LogIn():
    global y

    username = box1.get().strip()
    password = box2.get().strip()

    if username == "":
        messagebox.showerror(
            "Missing Username",
            "Please enter your username."
        )
        return

    if password == "":
        messagebox.showerror(
            "Missing Password",
            "Please enter your password."
        )
        return

    query = "SELECT USERNAME, PASSWORD FROM THEGREAT"
    sql.execute(query)

    users = sql.fetchall()

    authenticated = False

    for user in users:
        if user[0] == username and user[1] == password:
            authenticated = True
            break

    if authenticated:
        y = True

        messagebox.showinfo(
            "Login Successful",
            f"""
Welcome to RetinaVision AI

User:
{username}

You may now begin retinal image analysis.
"""
        )

    else:
        y = False

        messagebox.showerror(
            "Authentication Failed",
            "Invalid username or password."
        )

def OpenFile():
    username = box1.get()
    if y:
        try:
            a = askopenfilename()
            print(a)
            value, predicted_class, confidence, probabilities, recommendation = main(a)
            report = f"""
            RetinaVision AI
            Clinical Screening Report

            ━━━━━━━━━━━━━━━━━━━━━━

            Diagnosis:
            {predicted_class}

            Confidence:
            {confidence:.2f} %

            ━━━━━━━━━━━━━━━━━━━━━━

            Probability Distribution

            No DR               {probabilities[0]:.2f}%
            Mild                {probabilities[1]:.2f}%
            Moderate            {probabilities[2]:.2f}%
            Severe              {probabilities[3]:.2f}%
            Proliferative DR    {probabilities[4]:.2f}%

            ━━━━━━━━━━━━━━━━━━━━━━

            Disclaimer

            This AI prediction is intended for
            screening purposes only.

            Clinical confirmation by a qualified
            ophthalmologist is recommended.
            """

            messagebox.showinfo(
                "RetinaVision AI",
                report
            )

            # ---------------- PDF Report ----------------

            pdf_path = generate_pdf_report(
                image_path=a,
                username=username,
                predicted_class=predicted_class,
                confidence=confidence,
                probabilities=probabilities,
                recommendation=recommendation
            )

            messagebox.showinfo(
                "PDF Report Saved",
                f"Clinical report has been saved successfully.\n\nLocation:\n{pdf_path}"
            )

            # --------------------------------------------

            query = "UPDATE THEGREAT SET PREDICT = %s WHERE USERNAME = %s"
            

            sql.execute(query, (value, username))
            #print(query)
            connection.commit()

            #------********************Only use when required to send message
            #send(value, classes)
            #------*********************************************************
            image = Image.open(a)
            # plotting image
            file = image.convert('RGB')
            plt.imshow(np.array(file))
            plt.title(f"Diagnosis: {predicted_class} ({confidence:.2f}%)"
                      )
            plt.show()
            #print(image)
            print('Thanks for using the system !')
            #fn, text = os.path.splitext(a) #fn stands for filename
        except Exception as error:
            print("File not selected ! Exiting..., Please try again")


    else:
        messagebox.showwarning(
            "Login Required",
            "Please log in before analyzing a retinal image."
)


x = 0
y = False


def Register():

    username = box1.get().strip()
    password = box2.get().strip()

    if username == "":
        messagebox.showerror(
            "Missing Username",
            "Please enter a username."
        )
        return

    if password == "":
        messagebox.showerror(
            "Missing Password",
            "Please enter a password."
        )
        return

    query = "SELECT USERNAME FROM THEGREAT"
    sql.execute(query)

    users = sql.fetchall()

    for user in users:
        if user[0] == username:
            messagebox.showwarning(
                "Username Exists",
                "This username is already registered.\nPlease choose another one."
            )
            return

    query = """
    INSERT INTO THEGREAT (USERNAME, PASSWORD)
    VALUES (%s, %s)
    """

    sql.execute(query, (username, password))
    connection.commit()

    messagebox.showinfo(
        "Registration Successful",
        f"""
Welcome to RetinaVision AI

Account created successfully.

Username:
{username}

You may now log in.
"""
    )


#-----------------------------------------------------------------------------------------

load_dotenv()

connection = sk.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)

sql = connection.cursor()

root = Tk()

root.geometry('920x560')
root.title("RetinaVision AI")
root.configure(bg="#F5F9FC")


label1 = Label(
    root,
    text="🩺 RetinaVision AI",
    font=("Segoe UI", 28, "bold"),
    foreground="#1565C0",
    background="#F5F9FC"
)
label1.grid(row=0, column=0, columnspan=3, padx=30, pady=(25,5), sticky="W")


label_subtitle = Label(
    root,
    text="AI-Assisted Diabetic Retinopathy Screening",
    font=("Segoe UI", 14),
    foreground="#455A64",
    background="#F5F9FC"
)
label_subtitle.grid(row=1, column=0, columnspan=3, padx=35, pady=(0,2), sticky="W")


label_platform = Label(
    root,
    text="Clinical Decision Support Platform",
    font=("Segoe UI", 11),
    foreground="#78909C",
    background="#F5F9FC"
)
label_platform.grid(row=2, column=0, columnspan=3, padx=35, pady=(0,25), sticky="W")

label2 = Label(root, text="Username: ", font=('Segoe UI', 20))
label2.grid(padx=10, pady=10, row=3, column=0, sticky='W')

label3 = Label(root, text="Password: ", font=('Segoe UI', 20))
label3.grid(padx=10, pady=20, row=4, column=0, sticky='W')

box1 = Entry(root,width=30)
box1.grid(row=3, column=1)

box2 = Entry(root, show='*')
box2.grid(row=4, column=1)

button3 = Button(root, text="Register", command=Register)
button3.grid(padx=10, pady=20, row=5, column=1)

button1 = Button(root, text="Login", command=LogIn)
button1.grid(padx=10, pady=20, row=3, column=2)

button2 = Button(root, text="Analyze Retinal Scan", command=OpenFile)
button2.grid(padx=10, pady=20, row=4, column=3)

# concurrency control in InnoDB
# Read_locks useful when locks another user trying to update the value in the same row which is allocated for another user , both at the same time
#SELECT * FROM t1, t2 FOR SHARE OF t1 FOR UPDATE OF t2;
# START TRANSACTION;
# SELECT * FROM your_table WHERE state != 'PROCESSING'
#   ORDER BY date_added ASC LIMIT 1 FOR UPDATE;
# if (rows_selected = 0) { //finished processing the queue, abort}
# else {
# UPDATE your_table WHERE id = $row.id SET state = 'PROCESSING'
# COMMIT;
#
# // row is processed here, outside of the transaction, and it can take as much time as we want
#
# // once we finish:
# DELETE FROM your_table WHERE id = $row.id and state = 'PROCESSING' LIMIT 1;
# }

root.mainloop()
