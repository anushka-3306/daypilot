DayPilot - AI powered smart timetable

Intructions to Run the project:

1. Clone the github repo
2. navigate to the frontend folder and run npm install to install the node modules
3. navigate to the root folder to create the venv
    1. run python -m venv venv
    2. run source venv/Scripts/activate
    3. run pip install -r requirements.txt
4. in the database.py present in backend folder 
   SQLALCHEMY_DATABASE_URL = "postgresql://postgres:root@localhost/daypilot_db"
   change this and add your own postgres username and password
   here postgres is username and root is password

5. navigate to the root path and run uvicorn backend.main:app --reload
6. navigate to the frontend folder and run npm run serve
7. go to http://localhost:8080/ to see the app