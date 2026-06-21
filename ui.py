import tkinter as tk
from tkinter import messagebox, ttk
from PIL import Image, ImageTk
from notes_database import add_notes, rewrite_notes, get_file_names, get_file_content, delete_file

# Creating icons
def create_icon(path):
    opened_img = Image.open(path)
    opened_img = opened_img.resize((24, 24), Image.Resampling.LANCZOS)
    return ImageTk.PhotoImage(opened_img)

# Creating a warning popup
def alert_window(message):
    answer = messagebox.askyesno(
            "Warning!", # title of popup
            message
        )
    return answer

# Function for auto closing popup (smooth fade)
def auto_closing_popup(root, message):
    popup = tk.Toplevel(root, bg='#947651', bd=5, relief='ridge') # relief can only be visible when there's boarder width
    popup.overrideredirect(True) # removes standard title bars and borders for a smoother notification-like appearance.

    # Position the popup to the center
    w, h = 200, 50
    sw, sh = popup.winfo_screenwidth(), popup.winfo_screenheight()
    x = int((sw/2) - (w/2))
    y = int((sh/2) - (h/2))
    popup.geometry(f'{w}x{h}+{x}+{y}')

    label = tk.Label(popup, text=message, bg="#947651")
    label.pack(expand=True)

    # Define the recursive fading logic
    def fade_out(alpha=1.0):
        if alpha > 0:
            alpha -= 0.02 # Decreases the transparency
            popup.attributes('-alpha', alpha)

            # Call fade_out again after a short delay
            popup.after(20, lambda: fade_out(alpha))
        else:
            popup.destroy()

    # Wait for display duration, then start the fade out
    popup.after(2000, fade_out)

# Creates back button for toplevels
def create_back_button(toplevel):
    back_btn_icon = create_icon('img/back_button.png')
    back_btn = tk.Button(
        toplevel,
        text='Back',
        image=back_btn_icon,
        compound='left',
        font=('Times New Roman', 10),
        bg='#AC8D72',
        padx=10,
        borderwidth=0,          
        highlightthickness=0,   
        relief='flat',
        command=lambda: toplevel.destroy()
    )
    
    back_btn.image = back_btn_icon # Prevent garbage collection

    back_btn.pack(anchor='nw')
    return back_btn

# Handles when add notes button is pressed
def handle_add_note(window):

    # Calling function from backened to give result, then determine next popup
    result = add_notes()

    # User didn't send file
    if result is None:
        # messagebox.showinfo("Message", "User cancelled.")
        auto_closing_popup(window, 'User cancelled sending file :(')
        print("User cancelled")
        return

    # User entered an existing file
    if result["status"] == "duplicate":

        answer = alert_window("The file already exists.\nOverwrite it?")

        # User wants to overwrite the existing file
        if answer:

            rewrite_notes(
                result["file_name"],
                result["content"]
            )
            auto_closing_popup(window, 'Notes overwrite was successful!')
            print("Successfully Rewritten!")

        # User cancelled overwriting file
        else:
            auto_closing_popup(window, 'User cancelled file overwrite')
            print("User Cancelled")

    # New file has been saved
    elif result["status"] == "saved":
        auto_closing_popup(window, 'Notes were saved successfully ! :D')
        print("Saved successfully!")

# Handles when load button is pressed (load notes window pops up)
def load_notes_window(root):
    file_names = get_file_names()

    # Popup window for selecting a saved note
    selection = tk.Toplevel(root)
    selection.title("Select a file to load")
    selection.geometry('640x640')
    selection.configure(bg='#AC8D72') # Can also use dictionary syntax

    create_back_button(selection)

    title = tk.Label(
        selection,
        text='My Notes',
        font=('Times New Roman',16,'bold'),
        bg='#AC8D72'
    )
    title.pack(pady=(15,0))

    # To check if file was selected in the combo box
    def check_notes_combo():
        selected_notes = notes_combo.get()
        if selected_notes == placeholder:
            file_name = ''
        else:
            file_name = selected_notes
        return file_name

    # Command for Button (To change the text in label to the value selected from combobox)
    def show_notes():
        file_name = check_notes_combo()
        result = get_file_content(file_name)
        text_notes_box.delete("1.0", "end")
        text_notes_box.insert("1.0", result)

    # Creating frame for combobox and show button
    selection_frame = tk.Frame(selection, bg='#AC8D72')
    selection_frame.pack(pady=(5,0))

    # Creating the combobox
    placeholder = "Select Notes"
    notes_combo = ttk.Combobox(selection_frame, values=file_names, width=40, state='readonly')
    notes_combo.set(placeholder)
    notes_combo.pack()

    # Function to refresh combo box after an action (A plea for help/avoid errors)
    def refresh_notes_combo():
        notes_combo["values"] = get_file_names()
        notes_combo.set(placeholder)

    # Note box section
    note_box_frame = tk.Frame(
        selection,
        height=470,
        width=420,
        bg='#7E5D3F'
    )
    note_box_frame.pack(padx=10, pady=10)
    note_box_frame.pack_propagate(False)

    scrollbar = tk.Scrollbar(note_box_frame)
    scrollbar.pack(side='right', fill='y')

    text_notes_box = tk.Text(
        note_box_frame,
        wrap='word',
        yscrollcommand=scrollbar.set
    )

    def show(event=None):
        selected_file = notes_combo.get()

        note_content = get_file_content(selected_file)

        text_notes_box.delete("1.0", "end")
        text_notes_box.insert("1.0", note_content)

    notes_combo.bind("<<ComboboxSelected>>", show)

    text_notes_box.pack(side='left', fill='both', expand=True)
    scrollbar.config(command=text_notes_box.yview)

    
    # Modify Note Buttons Section
    modification_frame = tk.Frame(
        selection,
        bg='#AC8D72'
    )
    modification_frame.pack()

    # Handles the changes function
    def modify_update(root):
        file_name = check_notes_combo()

        if file_name:
            answer = alert_window('Are you sure you want to make changes to the file?')

            if answer:
                notes_content = text_notes_box.get("1.0", "end-1c")
                rewrite_notes(file_name,notes_content)
            
        else:
            auto_closing_popup(root,'Select a file to modify')

    changes_btn = tk.Button(
        modification_frame,
        text='Save Changes',
        font=('Times New Roman',10),
        bg='#7E5D3F',
        command=lambda:modify_update(root)
    )
    changes_btn.pack(side='left', padx=(0,20))

    # Handles the delete function in the modify section
    def modify_delete(root):
        file_name = check_notes_combo() # Already checked the placeholder yada3
        if file_name:
            answer = alert_window(f"Are you sure you want to delete '{file_name}'?")
            if answer:
                delete_file(file_name)
                refresh_notes_combo()
                auto_closing_popup(root,"Deletion was successful.")
        else:
            auto_closing_popup(root,'Select a file to delete')

    delete_modify_btn = tk.Button(
        modification_frame,
        text='Delete Notes',
        font=('Times New Roman',10),
        fg='white',
        bg='#FC0000',
        command=lambda: modify_delete(root)
    )
    delete_modify_btn.pack(side='right', padx=(20,0))

def start_app():
    
    # Create window
    window = tk.Tk()
    window.title("Personal AI Study Assistant")
    window.geometry("640x640")

    # Create header
    opened_img1 = Image.open('img/studyheader.jpg')
    tk_image = ImageTk.PhotoImage(opened_img1)

    header = tk.Label(window, image=tk_image)
    header.pack()

    # Create greeting label
    greeting = tk.Label(
        window,
        text='Welcome to your Personal AI Study Buddy!', 
        font=('Times New Roman',16,'bold'), 
        height=3
    )
    greeting.pack()

    # Creating notes section
    notes_frame = tk.Frame(window, bg='#CCB9A2', width=500 , height=120)
    notes_frame.pack()
    notes_frame.pack_propagate(False) # Prevent automatic resizing according to widgets inside frame

    note_heading = tk.Label(
        notes_frame, 
        text='Your Notes', 
        font=('Times New Roman',14,'bold'), 
        height=2, 
        bg='#CCB9A2'
    )
    note_heading.pack()

    # Frame for add notes and load notes button
    button_frame = tk.Frame(
        notes_frame,
        bg='#CCB9A2'
    )

    button_frame.pack()

    # Creating add notes button
    add_icon = create_icon('img/add_notes_button.png')

    add_notes_btn = tk.Button(
        button_frame,
        text='Add Notes',
        image=add_icon,
        compound='left',
        bg='#7E5D3F',
        font=('Times New Roman', 12),
        padx=10,
        command=lambda: handle_add_note(window)
    )

    add_notes_btn.image = add_icon # Not sure if this is needed??? #Update: I know why now!! INSANEEE

    add_notes_btn.pack(side='left', padx=50, pady=(0,10))

    # Creating load notes button
    load_icon = create_icon('img/load_notes_button.png')

    load_notes_btn = tk.Button(
        button_frame, 
        text='Load Notes',
        image=load_icon,
        compound = 'left',
        bg='#7E5D3F', 
        font=('Times New Roman',12,'normal'), 
        padx=10,
        command=lambda: load_notes_window(window)
    )

    load_notes_btn.image = load_icon # is this actually good practice??? # Update: Still wondering

    load_notes_btn.pack(side='right', padx=50, pady=(0,10))

    # Create exit button
    exit_btn = tk.Button(
        window, 
        text='Exit',
        font=('Times New Roman',12,'normal'),
        bg="#AD4B4B",
        command=exit
    )
    
    exit_btn.pack(pady=(10,0))

    # entry = tk.Entry()

    # listbox = tk.Listbox()

    # menu = tk.Menu()

    window.mainloop()