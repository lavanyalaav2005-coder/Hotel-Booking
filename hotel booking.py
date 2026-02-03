from tkinter import *
import tkinter.messagebox as messagebox
import pymysql  # pip install pymysql

# GUI Window Setup
root = Tk()
root.geometry("850x500")
root.title("Hotel Booking System")
root.configure(bg="silver")

# SQL Connection
def get_connection():
    return pymysql.connect(host="localhost", user="root", password="Mysql@12345", database="hotel_db")

# INSERT Booking
def save_data():
    room_no = room_entry.get()
    name = name_entry.get()
    room_type = room_type_var.get()
    days = days_entry.get()
    price = price_entry.get()

    if room_no == "" or name == "" or room_type == "" or days == "" or price == "":
        messagebox.showwarning("Warning", "All fields are required")
    else:
        con = get_connection()
        cursor = con.cursor()
        try:
            cursor.execute("""
                INSERT INTO bookings (room_no, customer_name, room_type, days, price_per_day)
                VALUES (%s, %s, %s, %s, %s)
            """, (room_no, name, room_type, days, price))
            con.commit()
            messagebox.showinfo("Success", "Room booked successfully")
        except pymysql.err.IntegrityError:
            messagebox.showerror("Error", "Room already booked")
        con.close()

# SEARCH Booking
def search_data():
    room_no = room_entry.get()
    if room_no == "":
        messagebox.showwarning("Warning", "Enter Room Number to Search")
    else:
        con = get_connection()
        cursor = con.cursor()
        cursor.execute("SELECT * FROM bookings WHERE room_no = %s", (room_no,))
        row = cursor.fetchone()
        if row:
            name_entry.delete(0, END)
            name_entry.insert(0, row[1])
            room_type_var.set(row[2])
            days_entry.delete(0, END)
            days_entry.insert(0, row[3])
            price_entry.delete(0, END)
            price_entry.insert(0, row[4])
        else:
            messagebox.showinfo("Not Found", "Room not booked yet")
        con.close()

# UPDATE Booking
def update_data():
    room_no = room_entry.get()
    name = name_entry.get()
    room_type = room_type_var.get()
    days = days_entry.get()
    price = price_entry.get()

    if room_no == "":
        messagebox.showwarning("Warning", "Room Number required for update")
    else:
        con = get_connection()
        cursor = con.cursor()
        cursor.execute("""
            UPDATE bookings 
            SET customer_name=%s, room_type=%s, days=%s, price_per_day=%s 
            WHERE room_no=%s
        """, (name, room_type, days, price, room_no))
        con.commit()
        messagebox.showinfo("Success", "Booking updated")
        con.close()

# DELETE Booking (Checkout)
def delete_data():
    room_no = room_entry.get()
    if room_no == "":
        messagebox.showwarning("Warning", "Enter Room Number to delete")
    else:
        con = get_connection()
        cursor = con.cursor()
        cursor.execute("DELETE FROM bookings WHERE room_no = %s", (room_no,))
        con.commit()
        messagebox.showinfo("Checked Out", "Room booking removed")
        con.close()

# GUI Labels and Entry Widgets
Label(root, text="Room Number", font=('Britannic Bold', 16), bg='cyan').place(x=60, y=60)
room_entry = Entry(root, font=('Britannic Bold', 16))
room_entry.place(x=250, y=60)

Label(root, text="Customer Name", font=('Britannic Bold', 16), bg='cyan').place(x=60, y=110)
name_entry = Entry(root, font=('Britannic Bold', 16))
name_entry.place(x=250, y=110)

Label(root, text="Room Type", font=('Britannic Bold', 16), bg='cyan').place(x=60, y=160)
room_type_var = StringVar()
room_type_dropdown = OptionMenu(root, room_type_var, "Single", "Double", "Deluxe", "Suite")
room_type_dropdown.config(font=('Britannic Bold', 16), bg='lightgray')
room_type_dropdown.place(x=250, y=155)

Label(root, text="Days", font=('Britannic Bold', 16), bg='cyan').place(x=60, y=210)
days_entry = Entry(root, font=('Britannic Bold', 16))
days_entry.place(x=250, y=210)

Label(root, text="Price (₹)", font=('Britannic Bold', 16), bg='cyan').place(x=60, y=260)
price_entry = Entry(root, font=('Britannic Bold', 16))
price_entry.place(x=250, y=260)

# Buttons
Button(root, text="Save", command=save_data,
       font=('Britannic Bold', 16), bg='brown', fg='white').place(x=250, y=320)
Button(root, text="Edit", command=update_data,
       font=('Britannic Bold', 16), bg='grey').place(x=350, y=320)
Button(root, text="Delete", command=delete_data,
       font=('Britannic Bold', 16), bg='purple', fg='white').place(x=450, y=320)
Button(root, text="Search", command=search_data,
       font=('Britannic Bold', 16), bg='skyblue', fg='black').place(x=560, y=320)

root.mainloop()
