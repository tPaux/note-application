A note writing application for University of Helsinki's Cyber Security Base course project. 
<br>
<br>
<b>The application contains serious security flaws:</b>
<ul>
	<li><b>A missing CSRF-token</b></li>
		<ul>
			<li>The vulnerability is seen and  commented in app/views.py and app/templates/home.html with instructions for how to fix it.</li>
		</ul>
	<li><b>Broken Access Control</b></li>
		<ul>
			<li>The vulnerability is seen and commented in app/views.py with instructions for how to fix it.</li>
		</ul>
	<li><b>Cross-Site Scripting (XSS)</b></li>
		<ul>
			<li>The vulnerability is seen in app/templates/home.html with comments on how to fix it.</li>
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
