# NexusFlow: Advanced Project Management Platform

NexusFlow is a comprehensive Project Management SaaS designed to streamline team collaboration and enhance productivity through intelligent workflow automation. Built with a robust Django backend and a dynamic React frontend, NexusFlow offers a scalable solution for managing complex projects.

## Key Features

- **Multi-Tenant Workspaces**: Organize teams into distinct workspaces (Makans) for better isolation and management.
- **Hierarchical Project Structure**: Manage projects (Projektos) and associated tasks (Kaams) with ease.
- **Intelligent Status Reporting**: AI-powered summary generation to provide instant project insights.
- **Role-Based Access Control**: Secure authentication and permission management.
- **Real-Time Updates**: Seamless status tracking and updates.

## Technology Stack

- **Backend**: Python 3, Django 6.0, Django REST Framework
- **Frontend**: React 18, Vite
- **Database**: SQLite (Development), PostgreSQL (Production ready)
- **Authentication**: JWT (JSON Web Tokens)

## Getting Started

### Prerequisites

- Python 3.8+
- Node.js 16+

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/nexusflow.git
   cd nexusflow
   ```

2. **Backend Setup**
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   python manage.py migrate
   python manage.py runserver
   ```

3. **Frontend Setup**
   ```bash
   cd frontend
   npm install
   npm run dev
   ```

4. **Access the Application**
   Open `http://localhost:5173` in your browser.

## Contributing

We welcome contributions! Please see `CONTRIBUTING.md` for details.

## License

This project is licensed under the MIT License.
