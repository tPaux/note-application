A note writing application for University of Helsinki's Cyber Security Base course project. 
<br>
<br>
<b>The application contains serious security flaws</b>
<br>
<br>
The flaws are introduced and explained with proposed fixes in the file <a href="https://github.com/tPaux/note-application/blob/main/the_flaws_explained.txt">the_flaws_explained.txt</a>.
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
