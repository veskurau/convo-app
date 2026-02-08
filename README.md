# Convo-app

## Description

A web application where users can post messages within various topic areas.

The application includes the following features:
- There are two types of user roles: regular users and administrators.
- Regular users can:
  - Create a user account consisting of a username and a password
  - Log in using the created credentials
  - Log out
  - Post messages to existing topic areas
  - View messages sent by others, which include the sender's username, time of sending, number of likes, and the topic area the message belongs to
  - Search for messages using keywords
  - Like their own messages and those sent by others
  - Filter messages based on topic areas
  - View statistics regarding the number of messages, page views, and registered users
- Administrators can:
  - Perform all actions available to regular users
  - Create new topic areas
  - Web-sovellus jossa käyttäjät voivat eri aihealueiden sisällä lähetellä viestejä


## Installation and setup

To run this application locally, follow these steps.

**1)** Requirements
 - Python 3.10 or newer
 - SQLite3

**2)** Clone/Unzip the project to your computer and navigate to the folder:

```bash
cd convo-main
```

**3)** Create an *.env*-file to the convo-main folder and add the following. Use the absolute path to the database file to ensure the application finds it correctly (hint: you can use terminal command `pwd` to find you absolute path in Linux/macOS, and in Windows command `echo %cd%`). Edit the .env file: 

In Linux/macOS:
```bash
DATABASE_URL=sqlite:////FULL/PATH/TO/YOUR/FOLDER/convo.db
SECRET_KEY=yoursecretkey
```

In Windows:
```bash
DATABASE_URL=sqlite:///C:/FULL/PATH/TO/YOUR/FOLDER/convo.db
SECRET_KEY=yoursecretkey
```

(Note: On Linux/Mac, start the path with sqlite:////. On Windows, use sqlite:///C:/path/to/convo.db)

**4)** Set up Python virtual environment:

Linux/macOS:
```bash
python3 -m venv venv
```

Windows:
```bash
python -m venv venv
```

**5)** Start virtual environment:

Linux/macOS:
```bash
source venv/bin/activate
```

Windows:
```bash
source venv\Scripts\activate
```

**6)** Environment dependencies are found in file [requirements.txt](./requirements.txt). 
Install these:

```bash
pip install -r requirements.txt
```

**7)** We are using a SQLite-database. Schema can be found [schema.sql](./schema.sql). Initialize the Database, by running the following command to create the database file and tables:

```bash
sqlite3 convo.db < schema.sql
```

**8)** Run the application in the virtual environment:

```bash
flask run
```

Open http://127.0.0.1:5000 in your browser.

