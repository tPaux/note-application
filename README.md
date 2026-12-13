A note making application for a University of Helsinki's Cyber Security Base course project. 
<br>
<b>The app contains serious security flaws:</b>
<ul>
	<li><b>A missing CSRF-token</b></li>
		<ul>
			<li>The vulnerability is seen and  commented in app/views.py and app/templates/home.html with instructions for how to fix it.</li>
		</ul>
	<li>Broken Access Control</li>
		<ul>
			<li>The vulnerability is seen and commented in app/views.py with instructions for how to fix it.</li>
		</ul>
	<li>Cross-Site Scripting (XSS)</li>
		<ul>
			<li>The vulnerability is seen in app/templates/home.html with comments on how to fix it.</li>
		</ul>
	<li>SQL Injection</li>
		<ul>
			<li>The vulnerability is seen in app/views.html with comments on how to fix it.</li>
		</ul>
	<li>Sensitive Data Exposure</li>
		<ul>
			<li>The vulnerability is seen in site_project/settings.py with comments on how to fix it and what it does.</li>
		</ul>
</ul> 
