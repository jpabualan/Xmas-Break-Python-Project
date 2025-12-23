import customtkinter
from tkinter import messagebox
from pytubefix import YouTube

#Defaults
customtkinter.set_appearance_mode("System")
customtkinter.set_default_color_theme("blue")

# #Frame
app = customtkinter.CTk()
app.geometry("600x400")
app.title("Youtube Downloader")

large_labels = ("Ubuntu", 30, "bold")
med_labels = ("Ubuntu", 20)
standard_text = ("Calibri", 14)
vid_qual = ["720p", "480p", "360p"]

def download_vid():
    try:
        link = link_entry.get()
        resolution_choice = res_var.get()
        vid_link = YouTube(link)
        vid = vid_link.streams.get_by_resolution(resolution_choice)
        vid.download()
        messagebox.showinfo("Downloaded!", "Just finished downloading!")
    except:
        messagebox.showerror("Error!", "Invalid link")
        
#Main program label
main_label = customtkinter.CTkLabel(app, text="Your Personal Youtube Downloader!", font=large_labels)
main_label.pack(padx = 10, pady= 10)

#Link input
link_label = customtkinter.CTkLabel(app, text="Paste link below", font=med_labels)
link_label.pack(padx = 10, pady = 10)

link_entry = customtkinter.CTkEntry(app, font=standard_text, width=350, height=40, placeholder_text="Paste link here")
link_entry.pack()

#Video quality choice
res_var = customtkinter.StringVar(value = vid_qual[0])
resolution_entry = customtkinter.CTkComboBox(app, values=vid_qual, variable=res_var)
resolution_entry.pack(padx = 10, pady = 10)

#Download
download_btn = customtkinter.CTkButton(app, width=10, height= 16, text="Download!", font=standard_text, command=download_vid)
download_btn.pack(padx = 10, pady = 10)

app.mainloop()