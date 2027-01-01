@echo off
echo Starting Forest Fire Prediction App...
echo.

start cmd /k "cd server\model && python app.py"
echo [Python Model] Starting on port 5000...

start cmd /k "cd server && npm start"
echo [Node Backend] Starting on port 4000...

start cmd /k "cd fireguard-ai && npm run dev"
echo [React Frontend] Starting on port 3000...

echo.
echo All services are starting up!
echo You can use the link provided to share your app.
