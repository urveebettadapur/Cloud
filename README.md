# Cloud
Project developed in guidance of a Cloud Computing Workshop.

Covered initial git commands such as:
- git status
- git add
- git commit 
- git push
- git log
- git clone
- git fetch
- git merge
- git pull

We have generated an app.py, test_app.py to demonstrate the working of the repo by cloning it on GitHub Codespaces.


### Functioning of each file:

app.py builds and runs your actual web application, while test_app.py automatically verifies that your web application works properly without bugs.

#### 1. app.py (Your Web Application)

This is your main program. It uses the Flask framework to create a web server that listens for visitors and sends back web pages.
• app = Flask(__name__): Creates the Flask web application instance.
• @app.route('/'): Defines the home page URL (/). When someone visits your website's main address, Flask knows to run the function right below it.
• def home(): return 'Hello from SDP!': Tells the server what to send back to the user's browser—in this case, the plain text "Hello from SDP!".
• app.run(...): Starts the live web server on port 5000 (or whatever port your cloud host assigns) so browsers can connect to it.

#### 2. test_app.py (Your Automated Quality Check)

This is a unit test file. Instead of you manually starting the server and opening a browser to check if your page loads, this script simulates a visitor in the background.
• from app import app: Imports your web app from app.py without actually starting the live server.
• app.test_client().get('/'): Creates a "fake" browser client and sends a simulated request to your home page (/).
• assert r.status_code == 200: Checks the server's response code. In web terminology, 200 OK means the page loaded successfully (as opposed to 404 Not Found or 500 Server Error). If the status code is anything other than 200, the test fails and alerts you that something broke.

#### How They Work Together

Whenever the app is updated or the latest changes are to be pushed to GitHub, test_app.py acts as a safety net to confirm that app.py code still works.