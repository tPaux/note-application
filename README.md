A note writing application for University of Helsinki's Cyber Security Base course project. 
<br>
<br>
<b>The application contains serious security flaws:</b>
<ul>
	<li><b>A missing CSRF-token</b></li>
		<ul>
			<li>The vulnerability is seen and  commented in app/views.py and templates/home.html with instructions for how to fix it.</li>
		</ul>
	<li><b>Broken Access Control</b></li>
		<ul>
			<li>The vulnerability is seen and commented in app/views.py with instructions for how to fix it.</li>
		</ul>
	<li><b>Cross-Site Scripting (XSS)</b></li>
		<ul>
			<li>The vulnerability is seen in templates/home.html with comments on how to fix it.</li>
		</ul>
	<li><b>SQL Injection</b></li>
		<ul>
			<li>The vulnerability is seen in app/views.html with comments on how to fix it.</li>
		</ul>
	<li><b>Sensitive Data Exposure</b></li>
		<ul>
			<li>The vulnerability is seen in site_project/settings.py with comments on how to fix it and what it does.</li>
		</ul>
</ul>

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
