# 🩸 Blood Donation Web App (Flask + DevOps)

A full-stack Blood Donation Web Application built using Flask and deployed using modern DevOps practices including Docker, CI/CD, and AWS.

---

## 🚀 Features
- Register blood donors with details (Name, Email, Mobile, Blood Group)
- Simple and user-friendly interface
- Backend powered by Flask (Python)
- Containerized using Docker for consistent environments
- Reverse proxy setup using Nginx
- Automated build and deployment using Jenkins
- Deployed on AWS EC2

---

## 🛠️ Tech Stack
- **Backend:** Flask (Python)
- **Frontend:** HTML, CSS, JavaScript
- **Containerization:** Docker
- **CI/CD:** Jenkins
- **Cloud:** AWS EC2
- **Web Server:** Nginx

---

## 📦 Architecture
User → Nginx → Flask App (Gunicorn) → Docker → AWS EC2

---

## ⚙️ Setup Instructions

### 1. Clone Repository
```bash
git clone https://github.com/AshishKarad/blood-donation-app.git
cd blood-donation-app

2. Run Locally

pip install -r requirements.txt
python app.py

🐳 Docker Setup
Build Image

docker build -t blood-app .

Run Container

docker run -d -p 5000:5000 blood-app

## 📊 Architecture Diagram

```mermaid
graph TD;
    A[User] --> B[Nginx Reverse Proxy];
    B --> C[Flask App (Gunicorn)];
    C --> D[Docker Container];
    D --> E[AWS EC2];

    F[GitHub Repo] --> G[Jenkins CI/CD];
    G --> H[Docker Build];
    H --> D;
```

🔄 CI/CD Pipeline
Jenkins pipeline used for build, test, and deployment
Automated Docker image build and deployment on EC2
Reduced manual effort and improved deployment speed

🌐 Deployment
Hosted on AWS EC2 instance
Nginx configured as reverse proxy
Application accessible via public IP

📈 Key Achievements
Reduced deployment time using automation
Improved application portability using Docker
Implemented end-to-end CI/CD pipeline

📌 Future Enhancements
Kubernetes deployment for scaling
HTTPS (SSL) setup
Monitoring using Prometheus & Grafana

👨‍💻 Author
Ashish Karad
DevOps Engineer | Linux | AWS | Docker | Jenkins

⭐ Support
If you like this project, give it a ⭐ on GitHub!
