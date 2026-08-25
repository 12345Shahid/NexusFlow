# NexusFlow (Multi-Tenant Project Management SaaS)

NexusFlow is a comprehensive, multi-tenant Project Management SaaS designed to streamline team collaboration. Built with a robust Django REST Framework backend and a dynamic React frontend, it offers scalable isolation for workspaces and AI-driven project insights.

## 🎯 Purpose
To showcase advanced backend architecture, specifically Multi-Tenant data isolation, hierarchical relational databases (Workspace → Project → Task), and custom Django REST Framework routing.

## 📸 Architecture & Workflow

```mermaid
flowchart TD
    subgraph Client [React Frontend]
        Auth["JWT Authentication"]
        Dash["Workspace Dashboard"]
        TaskUI["Task Manager"]
    end
    
    subgraph Data Isolation [Django Multi-Tenant DB]
        Makan["Makan (Workspace)"]
        Projekto["Projekto (Project)"]
        Kaam["Kaam (Task)"]
    end
    
    subgraph Features [Backend Features]
        AI["ai_khulasa (Mock AI Summary)"]
        AuthSystem["User & Permissions"]
    end
    
    Client -->|"Login"| AuthSystem
    AuthSystem -->|"Issue Token"| Auth
    Dash -->|"Bearer Token Request"| Makan
    Makan -->|"1:N Relationship"| Projekto
    Projekto -->|"1:N Relationship"| Kaam
    TaskUI <-->|"CRUD Operations"| Kaam
    Dash -->|"Generate Summary"| AI
    AI -->|"Reads Tasks"| Kaam
```

## ✨ Features

- **Multi-Tenant Workspaces**: Built on a hierarchical data model (`Makan` -> `Projekto` -> `Kaam`). Data is strictly isolated; users only see projects and tasks belonging to their assigned workspace (`Makan`).
- **AI Project Summaries**: Features a custom DRF `@action` (`ai_khulasa`) endpoint that processes the current state of all tasks within a project and generates an intelligent status summary.
- **Role-Based Access Control**: Secure token-based authentication (JWT) ensures that users can only modify data they own. The backend utilizes Django's `request.user` to scope database queries dynamically.
- **RESTful API**: Comprehensive API utilizing Django REST Framework's `ModelViewSets` for clean, DRY code architecture.

> [!NOTE]
> *Code Style Note: You may occasionally notice unconventional or non-English variable naming conventions (e.g., `Makan` for Workspace, `Projekto` for Project, `ai_khulasa` for AI Summary) throughout my repositories. This is an intentional stylistic experiment—a personal signature that adds a layer of character to the underlying robust logic.*

## ⚙️ Setup & Installation

### Prerequisites
- Python 3.8+
- Node.js 16+

### Installation
1. **Clone the repository**
   ```bash
   git clone https://github.com/12345Shahid/NexusFlow.git
   cd NexusFlow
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

Open `http://localhost:5173` in your browser to access the workspace.

## 📜 License
MIT License
