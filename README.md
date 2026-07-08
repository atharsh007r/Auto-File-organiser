☸File Organizer Pro -Let him keep our files organized

➤Overview:-
• File Organizer Pro is a Python automation utility that monitors a directory and automatically organizes files into categorized folders based on their file extensions.

• The application performs an initial scan of the selected directory and continues to monitor it in real time using the Watchdog library. Newly added files are automatically moved into their respective folders, reducing manual file management.

➤Features:-
1.Automatically organizes files by extension
2.Real-time directory monitoring using Watchdog
3.Automatic creation of destination folders
4.Supports duplicate filenames by generating unique names
5.Waits for locked files before moving them
6.Ignores temporary download files
7.Handles unknown file types by moving them to an *Others* folder
8.Uses Python's pathlib module for modern file system operations
9.Provides timestamped logging for better monitoring

➤Supported Categories:-
| Category  | Supported Extensions                                            |

| --------- | --------------------------------------------------------------- |

| Videos    | mp4, mkv, avi, mov, webm                                        |

| Images    | jpg, jpeg, png, gif, bmp, svg, webp, avif, jfif                 |

| Documents | pdf, txt, doc, docx, docm, xls, xlsx, ppt, pptx, csv, rtf, html |

| Audio     | mp3, wav, ogg, flac, aac, wma, alac                             |

| Archives  | zip, rar, 7z, tar, gz                                           |

| Others    | Any unsupported file type                                       |
 -----------------------------------------------------------------------------

➤Technologies Used:
1.Python
2.Pathlib
3.Watchdog
4.Shutil
5.Logging

➤Project Structure:
file-organizer-pro/
│
├── file_organizer_pro.py
├── README.md
└── requirements.txt

➤Installation:

1.Clone the repository:
git clone [text](https://github.com/atharsh007r/Auto-File-organiser)

2.Install the dependencies:
pip install -r requirements.txt

➤Running the Application:

1.Execute the script:
    python file_organizer_pro.py

2.When prompted, enter the directory you want to monitor.
    Example:
    Enter folder path:C:\Users\Username\Downloads

The application will:
‣Organize all existing files in the directory.
‣Continue monitoring the directory for newly created files.
‣Automatically organize new files as they are added.
‣To stop monitoring, press Ctrl + C.

➤Example:
‣Before Organization

Downloads/
│
├── image.jpg
├── movie.mp4
├── report.pdf
├── music.mp3
├── archive.zip
└── notes.txt

‣After Organization

Downloads/
│
├── Images/
│   └── image.jpg
│
├── Videos/
│   └── movie.mp4
│
├── Documents/
│   ├── report.pdf
│   └── notes.txt
│
├── Audios/
│   └── music.mp3
│
├── ZIPs/
│   └── archive.zip
│
└── Others/

➤Screenshots:
![alt text](image-1.png)
![alt text](image-2.png)
![alt text](image-3.png)
![alt text](image-4.png)

➤Working flow:
1.The application scans the selected directory.
2.Each file extension is identified.
3.A category is assigned based on the extension.
4.Destination folders are created if they do not already exist.
5.Locked files are retried until they become available.
6.Duplicate filenames are automatically renamed to prevent overwriting.
7.The Watchdog observer continues monitoring the directory for newly created files.

➤Future Enhancements:
•User-configurable file categories
•Graphical user interface
•Automatic startup on system boot
•File operation history
•Cross-platform packaging

➤Author
Aathars V
Computer Science and Business Systems
R.M.D Engineering College