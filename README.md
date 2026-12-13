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

<b>How to run the application:</b>
<br>
<p>1. Create a virtual environment:<br>
	<b>Shell</b>
	<br>
	<code>python -m venv venv</code>
	<code>source venv/bin/activate</code>
</p>

<p>2. Install dependencies:<br>
	<b>Shell</b>
	<br>
	<code>pip install -r requirements.txt</code>
</p>

<p>3. Set the Django secret key:
	<b>Shell</b>
	<code>export DJANGO_SECRET_KEY="your-secret-key"</code>
</p>

<p>4. Apply database migrations:
	<b>Shell</b>
	<code>python manage.py migrate</code>
</p>

<p>5. Start the development server:
	<b>Shell</b>
	<code>python manage.py runserver</code>
</p>

<p>6. Open the application:<br>
	http://127.0.0.1:8000
</p>

