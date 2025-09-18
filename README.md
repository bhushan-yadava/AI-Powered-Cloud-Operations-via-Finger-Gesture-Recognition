✋🤖 AI-Powered Cloud Operations via Finger Gesture Recognition

Control AWS Cloud resources with hand gestures!
This project uses Computer Vision (OpenCV + cvzone), Flask, and AWS Boto3 to start, stop, and list EC2 instances using simple real-time hand gestures captured from a webcam.

📂 Project Structure

gesture-cloud-ops/
│── client/
│   └── camera_client.py     # Client: captures gestures & sends to server
│── server/
│   └── app.py               # Server: Flask API to control AWS EC2
│── requirements.txt         # Python dependencies
│── Dockerfile               # Build container for server
│── docker-compose.yml       # Compose file for server + client setup
│── README.md                # Documentation
│── .vscode/
│   ├── launch.json          # VS Code debugger config
│   └── settings.json        # VS Code workspace settings

🚀 Features

🎥 Real-time Hand Gesture Recognition (via webcam).

☁️ Automates AWS EC2 actions (start, stop, list).

🔗 RESTful Flask API backend.

🐳 Dockerized setup for easy deployment.

🖥 Pre-configured VS Code debug environment.

🖐 Supported Gestures
Gesture	Action
☝ (Index finger)	Start EC2 instance
✌ (Index + Middle fingers)	Stop EC2 instance
🖐 (All fingers)	List EC2 instances
⚙️ Setup Instructions
1️⃣ Clone the repo
git clone https://github.com/your-username/gesture-cloud-ops.git
cd gesture-cloud-ops

2️⃣ Create & activate virtual environment
python -m venv venv
.\venv\Scripts\Activate.ps1   # Windows PowerShell

3️⃣ Install dependencies
pip install -r requirements.txt

4️⃣ Configure AWS credentials
aws configure


Add:

AWS Access Key ID

AWS Secret Access Key

Default region (e.g. us-east-1)

5️⃣ Run the server
cd server
python app.py

6️⃣ Run the client
cd client
python camera_client.py

🐳 Docker Setup
Build and run with Docker Compose
docker-compose up --build


This will spin up:

Flask server (on port 5000)

Gesture client (sending commands to server)

📡 API Endpoints
Endpoint	Method	Description
/	GET	Health check
/gesture	POST	Accepts { "gesture": "..." } → triggers EC2 action
Example request
Invoke-WebRequest -Uri "http://127.0.0.1:5000/gesture" `
  -Method POST `
  -ContentType "application/json" `
  -Body '{"gesture":"list_instances"}'

🛠 Tech Stack

Python 3.11+

OpenCV + cvzone (gesture recognition)

Flask (API backend)

Boto3 (AWS SDK for Python)

Docker + Docker Compose

VS Code (pre-configured launch/debug)

🔮 Future Improvements

Map gestures to multiple EC2 instances.

Extend gestures to control S3, RDS, or Lambda.

Build a web dashboard to visualize gestures & logs.

Deploy using Kubernetes.
