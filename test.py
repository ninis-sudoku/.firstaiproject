import tkinter as tk

root = tk.Tk()
root.geometry("200x200")
root.pack_propagate(False)

# 1. Load the icon image
icon_img = tk.PhotoImage(file="img/back_button.png")

# 2. Assign the image to the button
icon_button = tk.Button(root, image=icon_img, relief='flat', command=lambda: print("Clicked!"))
icon_button.pack(pady=20)

root.mainloop()

# ------------------------------------------------

    delete_icon = create_icon('img/delete_icon.png')

    delete_notes_btn = tk.Button(
        notes_frame,
        text='Delete Notes',
        image=delete_icon,
        compound='left',
        bg='#CCB9A2',
        font=('Times New Roman',9,'normal'),
        fg='#FC0000',
        relief='flat'
    )

    delete_notes_btn.image = delete_icon

    delete_notes_btn.pack(side='right', anchor='e')