A note writing application for University of Helsinki's Cyber Security Base course project. 
<br>
<br>
<b>The application contains serious security flaws</b>
<br>
<br>
The flaws are introduced and explained with proposed fixes below after the instructions on how to run the app.
<br>
<br>
<b>This application should only be run in a controlled test environment</b>
<br>
<br>
<b>Running the application</b>
<br>
<br>
Create a virtual environment:

```bash
python -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Set the Django secret key:

```bash
export DJANGO_SECRET_KEY="your-secret-key"
```

Apply database migrations:

```bash
python manage.py migrate
```

Start the server:

```bash
python manage.py runserver
```



Follow the instructions on your shell screen to open the application in your browser.
<br>
<br>


For this project the 2017 OWASP list (https://owasp.github.io/www-project-top-ten/2017/A3_2017-Sensitive_Data_Exposure.html) was used as a reference.

FLAW 1: A6:2017-Security Misconfiguration

https://github.com/tPaux/note-application/blob/main/app/views.py#L3
https://github.com/tPaux/note-application/blob/main/app/views.py#L24
https://github.com/tPaux/note-application/blob/main/templates/home.html#L16

In this Django project, the CSRF token is working for user login and registration forms, but not in the form for writing notes. The CSRF token was removed by first importing ”csrf_exempt from django.views.decorators.csrf” (line 3 in views.py), and then disabling the CSRF from working with a @csrf_exempt -decorator on line 23 in the views.py file. These changes are needed, as Django is build to require CSRF token by default for security reasons. Another change to disable the CSRF token was needed in the home.html -file, where the jinja command {{% csrf_token %}} was purposedly left unwritten inside the html form for writing notes.

A developer could disable CSRF by using @csrf_exempt decorator for example for debugging reasons, and if left in place it introduces a serious security vulnerability.

The vulnerability demonstrated in pictures:
https://github.com/tPaux/note-application/blob/main/csrf_prize.png showing the attack page on different port (8001)
https://github.com/tPaux/note-application/blob/main/csrf_attack_html.png showing the html code for the attack page
https://github.com/tPaux/note-application/blob/main/csrf_attack.png showing the front page after claiming the "prize". There's a new note that was created with the attack.
https://github.com/tPaux/note-application/blob/main/csrfattacksite.png Showing the note created with the attack.

To fix this flaw in the application the most incremental parts would be to add a jinja command {{% csrf_token %}} to home.html on line 16. The @csrf_exempt -decorator in the views.py file line 23 should also be removed, and the import ”csrf_exempt from django.views.decorators.csrf” on line 3 would not be needed anymore in this application.

FLAW 2: A5:2017-Broken Access Control

https://github.com/tPaux/note-application/blob/main/app/views.py#L45

In the application there is a feature, where a user can write a note in a form, and after sending the note a link to the specific note appears under the note writing form on the home.html -file. The link directs the user to an address like http://url/notes/note.id. The flaw in the code is found on the views.py file in line 45. In the view_note -function the note is searched only by the name of the database table ”Note” and the note id number. It doesn’t check who is viewing the note, so every note saved in the database can be seen by simply modifying the note id number in the browser’s address field.

A demonstration in pictures: https://github.com/tPaux/note-application/blob/main/bobsnotes.png is showing bob's frontpage with his notes. As seen, he has notes from id 2 onwards to id 6. Here you can see a note with id 1, which is not bob's note: https://github.com/tPaux/note-application/blob/main/not_bobs_note.png

To fix this issue, the view_note function should make sure that the user wanting to see the specific note should be the same, who wrote it. This can be done simply by adding the functionality in the function body on line 45. The Flawed version is ”note = get_object_or404(Note, id=note_id).” The more secure version would be ”note = get_object_or404(Note, id=note_id, user=request.user)”, where the added part user=request.user makes sure the note is only viewed by those, who wrote it in the first place.


FLAW 3: A7:2017-Cross-Site Scripting (XSS)

https://github.com/tPaux/note-application/blob/main/app/views.py#L9
https://github.com/tPaux/note-application/blob/main/app/views.py#L47

Cross-Site Scripting is made possible in the app on line 47 in the views.py file. This line tells Django that the notes are safe and by doing so allows running scripts from the note content box. The security flaw can be tested by writing a javascript command (for example ”<script>alert("XSS-test")</script>”) in the note content box in the form for writing notes on the front page. When the note is opened, the javascript command runs on the page. See <a href="https://github.com/tPaux/note-application/blob/main/xss.png">xss.png</a>.

This security flaw can be fixed by simply removing the line "note.content = mark_safe(note.content)" from view.py.

FLAW 4: A1:2017-Injection

https://github.com/tPaux/note-application/blob/main/app/views.py#L54

A vulnerability for an SQL injection was written in the code first by allowing Django to use direct SQL queries by adding ”from django.db import connection” to import sections of views.py. This itself does not make the application unsafe for an SQL injection, but it allows the python search function to make a query written in SQL. The unsafe SQL query is seen in views.py file on line 65. The query is as follows:

”SELECT id, topic, content FROM app_note WHERE topic LIKE’%{query}%’”

To demonstrate this vulnerability here are two pictures showing an injection. In the first picture https://github.com/tPaux/note-application/blob/main/sqlinjection.png we can see an injection written in the search field. In the second picture https://github.com/tPaux/note-application/blob/main/sqlinjectionresults.png we can see the results the injected search gave. It contais all the rows that are saved in the database, including the first piece, which is not bob's.

The SQL query in views.py is written without parametrization, which allows a malicious user to insert their own SQL statements in the entry field for execution.

To fix this issue a safer option for a direct SQL command should be written with using parameters:

sql=f"SELECT * FROM app_note WHERE topic LIKE %s"

with connection.cursor() as cursor:
<br>
&nbsp; &nbsp; &nbsp; &nbsp; cursor.execute(sql, [f"%{query}%"])
<br>
&nbsp; &nbsp; &nbsp; &nbsp; notes = cursor.fetchall()

These corrections are commented in the code on lines 57 and 61.

In this version the LIKE operator allows the user to search for text in note topics that match a specific pattern. The % character in an SQL LIKE pattern is a wildcard that matches zero or more characters. However, %s is not a wildcard. It is a placeholder for a parameter that is passed separately to the database driver. The expression [f”%{query}%”] creates the search pattern using the user’s input. The main difference to the unsafe query is that the secure query keeps the user’s input separate from the SQL statement. This prevents it from being interpreted as executable SQL code.


FLAW 5: A3:2017-Sensitive Data Exposure

https://github.com/tPaux/note-application/blob/main/site_project/settings.py#L27

A file settings.py at site_project/ contains a line DEBUG = True, which makes detailed debug content visible for everyone using the app. This potentially can expose sensitive data about the application and when the feature is leaved on, is a serious security flaw.

A picture of the vulnerability: https://github.com/tPaux/note-application/blob/main/sensitive_data.png

To fix this, DEBUG = False should be used in the published app. 


