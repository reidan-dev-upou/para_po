# para_po
CMSC-202 : Final Project | Para Po! Jeepney Route Finder | Team HEX

PARA PO! JEEPNEY ROUTE FINDER
Team HEX | Group 16 | Option A

1. HOW TO RUN THE PROGRAM
--------------------------------------------------
Requirements: Python 3 (standard library only).

Step 1: Install Python 3 if not already installed.


Step 2: Download and extract the ZIP file.


Step 3: Open the extracted project folder in VS Code.


Step 4: Go to Terminal > New Terminal.


Step 5: Type the following command and press Enter.


        Windows: python main.py
        macOS:   python3 main.py


Step 6: Once the main menu appears, enter your
        preferred menu option to start using the program.


Note: No additional Python packages are required.


2. TEAM MEMBERS AND ROLES
--------------------------------------------------
Karol Anne Panaligan – Team Lead
Reiniel Dan Pablo – Integration Lead
Andrian Mondares – Data and Files Lead
Jose Paolo Romano Aguiluz – Quality and Testing Lead
Kayleen Rosette Lagunday – Documentation Lead
Mary Rose Ramos – Member
Dan Louis Faurillo – Member


3. GROUP SEED AND SETTINGS
--------------------------------------------------
Group Seed: 16497

Base fare: PHP 13.00
Base distance: 3 km
Fare per extra kilometer: PHP 1.75
Discount: 15% (students, senior citizens and PWDs)

The fare is computed per ride, with extra kilometers rounded up.


4. REQUIREMENT CHECKLIST
--------------------------------------------------

------------------------------------------------------------------------------------------------------------------------------------
Topic                   | Status | File Name                       | Function Name
------------------------|--------|---------------------------------|---------------------------------------------------------------
Sequential statements   | Met    | src/features/menu.py            | update_setup_header(), show_setup_header()
Conditionals            | Met    | src/features/menu_option_1.py   | find_route(), get_search_inputs()
Loops                   | Met    | src/features/menu.py            | show_main_menu()
                        |        | src/features/menu_option_4.py   | get_most_searched_destinations()
Functions               | Met    | src/features/, src/lib/         | See Function Ownership Table in design_document.pdf
Recursion               | Met    | src/lib/utils.py                | search_recursively()
Lists and strings       | Met    | src/features/menu_option_2.py   | get_stop_names()
                        |        | src/features/menu_option_3.py   | choose_route()
Dictionaries            | Met    | src/lib/utils.py                | build_route_graph()
                        |        | src/features/menu_option_4.py   | get_most_searched_destinations()
File manipulation       | Met    | src/lib/io/__init__.py          | read_csv(), overwrite_csv(), append_csv()
                        |        | src/lib/io/trip_history.py      | add_trip_history(), read_trip_history()
Input validation        | Met    | src/lib/io/__init__.py          | read_menu_input()
                        |        | src/features/menu_option_1.py   | validate_input_stop(), get_search_inputs()
Missing or broken files | Met    | src/lib/io/__init__.py          | read_csv()
                        |        | src/lib/io/trip_history.py      | read_trip_history()
Standard library only   | Met    | All Python files                | All functions
Comments and naming     | Met    | All Python files                | All functions with docstrings and author tags
------------------------------------------------------------------------------------------------------------------------------------

5. DEMO VIDEO
--------------------------------------------------
https://youtu.be/-v2skK-R1Ic


6. AI USE DECLARATION
--------------------------------------------------
Member, AI tool, what was asked, how it helped.
1. Karol Anne Panaligan, ChatGPT, Asked for explanations of Git commands, Python concepts, error messages and the use of patch(). This helped me understand Git as a first-time user and how to isolate test data from existing CSV files. I also sought guidance on which tool to use to consolidate and edit the demo video. 
2. Kayleen Rosette Lagunday, Canva & Gemini, Canva to edit the video and Gemini to explain to me how to navigate github.
3. Jose Paolo Aguiluz, Gemini, I used AI to explain to me how to use github(pull, merge, commit, push, grep, restore, log, status)
4. Mary Rose Ramos, ChatGPT, I used ChatGPT to get beginner-friendly explanations of functions, loops , recursions and other programming concepts used in the project because I found many reference videos and files were often too technical and difficult to follow. I also used it to understand unfamiliar functions in utils.py and why they were needed also in a beginner-programming term. I also used it to explain GitHub.
5. Andrian Mondares, ChatGPT, I used ChatGPT to get explanations of programming syntax and built-in class modules.
6. Reiniel Dan Pablo, Claude, Asked for explanations of Python concepts: dict.setdefault(), the difference between isdecimal() and isdigit() for validating numeric input, and asked to make the recursive function flow <ELI5> for the sample guide decks.
7. Dan Louis Faurillo, ChatGPT, I used ChatGPT for GitHub setup, explaining concepts, and explaining errors.