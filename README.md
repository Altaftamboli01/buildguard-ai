# BuildGuard AI

## AI-Powered Building Inspection, Deterioration Screening and Maintenance Management Platform

BuildGuard AI is a web-based platform designed to support building inspections, monitor visible deterioration, manage maintenance activities and assist building professionals through AI-powered image and video analysis.

The platform aims to bring building owners, inspectors, contractors and administrators together in one centralized system.

Project Status: Under Development

## Project Objectives

- Digitize building inspection and maintenance workflows.
- Manage building information and inspection records.
- Support image and video uploads for building inspections.
- Detect visible surface defects using computer vision.
- Maintain inspection history and repair records.
- Provide preliminary deterioration-risk screening.
- Improve communication between building owners, inspectors and contractors.

## Key Features

### 1. User Authentication and Role Management

- Secure user registration and login.
- Role-based access control.
- Admin approval for Inspector and Contractor accounts.
- Automatic approval for Building Owner accounts.
- User profile management.

### 2. Building Management

- Register and manage buildings.
- Store building information and construction details.
- Assign inspectors and contractors to buildings.
- View building information and details.
- Manage building ownership and access permissions.

### 3. Inspection Management

- Create and schedule building inspections.
- Assign approved inspectors.
- Track inspection status.
- Record inspection observations.
- Filter and view inspection records.
- Maintain building-wise inspection history.

### 4. AI-Based Building Analysis (Planned)

- Image-based visible defect detection.
- Crack and surface deterioration screening.
- Video-based inspection analysis.
- AI-assisted inspection reports.
- Preliminary deterioration-risk categorization.

### 5. Maintenance Management (Planned)

- Assign repair and maintenance tasks.
- Track contractor work progress.
- Upload before-and-after repair photographs.
- Maintain maintenance records.

## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, Django 5.2 |
| API Development | Django REST Framework |
| Frontend | React.js |
| Database | SQLite (Development), PostgreSQL (Planned) |
| Computer Vision | OpenCV (Planned) |
| Object Detection | YOLO (Planned) |
| Machine Learning | Scikit-learn (Planned) |
| Video Processing | FFmpeg (Planned) |
| Version Control | Git and GitHub |
| Deployment | Docker and AWS (Planned) |

## User Roles

| Role | Responsibilities |
|---|---|
| Admin | Manage users, approvals and platform operations |
| Building Owner | Register buildings and manage inspections |
| Inspector | Conduct inspections and record observations |
| Contractor | Handle assigned maintenance and repair tasks |

## Project Structure

```text
buildguard-ai/
│
├── frontend/
├── backend/
│   ├── config/
│   ├── accounts/
│   ├── buildings/
│   ├── inspections/
│   └── manage.py
│
├── ai/
├── docs/
├── infrastructure/
├── tests/
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Setup

### Prerequisites

- Python 3.11 or above
- Git
- Node.js and npm
- Visual Studio Code

### 1. Clone the Repository

```bash
git clone https://github.com/Altaftamboli01/buildguard-ai.git
cd buildguard-ai
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install Backend Dependencies

```bash
cd backend
pip install django==5.2.20
pip install djangorestframework django-cors-headers
```

### 4. Apply Database Migrations

```bash
python manage.py migrate
```

### 5. Create an Admin Account

```bash
python manage.py createsuperuser
```

### 6. Start the Development Server

```bash
python manage.py runserver
```

Backend URL:

http://127.0.0.1:8000/

Django Admin:

http://127.0.0.1:8000/admin/

## Testing

Run inspection module tests:

```bash
python manage.py test inspections
```

Run all backend tests:

```bash
python manage.py test
```

The Inspection Management module currently passes all seven automated tests.

## Development Roadmap

- [x] Django backend initialization
- [x] Custom user authentication
- [x] Role-based permissions
- [x] Building registration and management
- [x] Building assignment management
- [x] Inspection management APIs
- [x] Inspection status management
- [x] Inspection history
- [x] Initial inspection automated tests
- [ ] Inspection image and video upload module
- [ ] AI-based visible defect detection
- [ ] Video inspection analysis
- [ ] Maintenance and contractor workflow
- [ ] AI-assisted inspection reporting
- [ ] Predictive deterioration-risk assessment
- [ ] Frontend integration
- [ ] Dockerization and deployment

## Future Scope

- IoT sensor integration for building monitoring.
- Drone-based building inspection media.
- Historical deterioration analysis.
- AI-assisted maintenance recommendations.
- Cloud-based media storage.
- Advanced inspection dashboards and analytics.

## Important Disclaimer

BuildGuard AI is intended as an inspection-support and preliminary deterioration-screening platform. Image and video analysis cannot independently establish structural integrity, load-bearing capacity or building safety. Professional inspection and engineering assessment remain necessary.

## Developer

Altaf Salim Tamboli

B.Sc. Computer Science Student

GitHub: https://github.com/Altaftamboli01

Project Repository: https://github.com/Altaftamboli01/buildguard-ai

BuildGuard AI - Making Building Inspection Smarter Through Technology.
