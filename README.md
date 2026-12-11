
# Transportation Management System

**Developer:** Mujtaba Karimi  
**Course:** CSCI 1620  
**University:** University of Nebraska at Omaha  
**Semester:** Fall 2026  

## Personal Motivation

This project was inspired by my daily responsibilities as a 
Refugee Navigator. Many of the patients I serve face language 
and transportation barriers when accessing healthcare services.

Patients frequently contact me and request assistance arranging 
transportation through Medicaid to attend appointments with 
their primary care providers (PCPs). My responsibility is to 
collect their appointment information, coordinate pickup times, 
and arrange return transportation when needed.

Managing these requests requires accuracy, organization, and 
attention to detail. Even a small scheduling error can cause 
a patient to miss an important medical appointment.

This professional experience motivated me to develop a 
Transportation Management System that organizes transportation 
requests, reduces scheduling errors, and maintains records 
for future reference.

Rather than creating an application simply to fulfill a course 
requirement, I wanted to apply my programming knowledge to a 
real challenge that I encounter in my daily work.

## Project Objective

The objective of this application is to simplify transportation 
coordination through an organized and user-friendly desktop 
application.

The system allows users to manage transportation requests, 
validate appointment information, and maintain records.

My goal was to connect the programming concepts I learned 
throughout this semester with my professional responsibilities.

## Application Features

- Add new transportation requests.
- Update existing transportation requests.
- Delete requests with confirmation.
- Clear input fields without deleting saved records.
- Display transportation records in an organized table.
- Validate client identification numbers.
- Validate appointment dates and times.
- Prevent incorrect transportation time sequences.
- Automatically save and retrieve transportation records.
- Display meaningful error and confirmation messages.

## Technical Implementation

The application incorporates the following programming 
technologies and concepts:

- Python 3
- Tkinter graphical user interface
- Model-View-Controller (MVC) architecture
- Object-Oriented Programming (OOP)
- Classes and objects
- Data encapsulation
- Inheritance
- CSV file handling
- Exception handling
- Input validation
- Type hints
- Docstrings

## MVC Architecture

The application follows the Model-View-Controller architecture 
to separate data management, graphical interface, and 
application logic.

### Model

The Model manages transportation records, validates user 
input, and handles saving and loading CSV files.

### View

The View creates the graphical user interface, including 
input fields, buttons, and the transportation records table.

### Controller

The Controller connects the Model and View. It processes 
user actions, manages application operations, and displays 
confirmation and error messages.

## Project Structure

- main.py: Application entry point.
- model.py: Data management, validation, and storage.
- view.py: Graphical user interface.
- controller.py: Application logic and communication.
- transportation.csv: Persistent data storage.
- README.md: Project documentation.

## How to Run

Open the project folder in a terminal and execute:

    python3 main.py

The application uses Python's standard library and does not 
require additional Python packages. Tkinter must be available 
in the Python installation.

## Input Requirements

- Client ID: Numeric characters only.
- Destination: Required.
- Appointment date: MM/DD/YYYY.
- Appointment time: HH:MM.
- Pickup time: HH:MM.
- Return time: HH:MM.
- All time entries use the 24-hour format.
- Pickup time must precede the appointment.
- Return time must follow the appointment.

## Application Testing

The following functions were successfully tested:

| Test | Result |
|---|---|
| Application startup | Passed |
| Add transportation request | Passed |
| Update transportation request | Passed |
| Delete transportation request | Passed |
| Clear input fields | Passed |
| Empty field validation | Passed |
| Invalid client ID validation | Passed |
| Invalid date validation | Passed |
| Invalid transportation time validation | Passed |
| CSV saving and loading | Passed |

Testing helped me verify that the application responds 
appropriately to both valid and invalid user input.

## Challenges and Problem-Solving

One of the challenges I encountered during development was 
connecting the Model and Controller correctly.

While testing the Update function, the application generated 
an AttributeError because the Controller was attempting to 
call a method that was missing from the Model.

With debugging assistance, I identified the missing method, 
corrected the implementation, and successfully tested the 
application again.

This experience helped me understand the importance of 
communication between classes, consistent method names, 
debugging, and testing individual application functions.

## Learning Outcomes

Throughout this project, I developed a better understanding 
of how individual programming concepts work together to 
create a functional desktop application.

In particular, I strengthened my understanding of:

- Organizing applications using MVC architecture.
- Separating graphical interfaces from data management.
- Working with classes, objects, and inheritance.
- Managing persistent data through CSV files.
- Handling exceptions and invalid user input.
- Identifying and resolving programming errors.
- Testing application functionality.
- Documenting and publishing a software project.

I also learned that software development involves more 
than writing code. It requires understanding a problem, 
designing a solution, testing functionality, identifying 
errors, and improving the implementation.

## Privacy and Limitations

Client confidentiality is an important responsibility 
in my professional work.

Therefore, all demonstration records used in this project 
contain fictional information. No actual patient information 
or confidential healthcare records are included.

This application is an educational prototype that supports 
same-day transportation requests. It does not directly 
connect to Medicaid or book transportation services.

## Future Improvements

Potential improvements include:

- Automatic pickup and return time suggestions.
- Optional return transportation.
- Transportation driver assignments.
- Appointment reminders.
- Scheduling conflict detection.
- Search and filtering options.
- Transportation status tracking.
- Secure database integration.
- Authorized user access.

These improvements could make the application more useful 
in a professional healthcare or community service environment.

## AI Acknowledgment

ChatGPT was used to assist with project planning, code 
generation, development and debugging.



## Personal Reflection

My academic and professional journey has taught me that 
knowledge becomes more valuable when it is applied to 
real-world problems.

As someone working directly with refugee communities, 
I regularly witness how seemingly simple challenges, 
such as transportation, can affect a person's ability 
to access essential healthcare services.

This project allowed me to approach one of those challenges 
from a technological perspective.

For me, this application represents more than a computer 
science assignment. It represents a meaningful connection 
between technology, healthcare accessibility, and human 
services.

My experience throughout this course has encouraged me 
to continue developing technical skills and exploring how 
technology can contribute to practical solutions for the 
communities I serve.
