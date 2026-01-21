# Career Assessment Dashboard

A full-stack web application for managing student career assessments with a modern React frontend and FastAPI backend.

## 🚀 Features

- **Student Management**: Add, view, and delete student assessment records
- **Assessment Tracking**: Track student interests and aptitude scores
- **Dashboard Analytics**: View statistics including total students, average scores, and high performers
- **Responsive Design**: Mobile-friendly interface using Tailwind CSS
- **Real-time Updates**: Instant dashboard refresh when new students are added

## 🛠 Tech Stack

### Backend
- **FastAPI**: Modern, fast web framework for building APIs
- **SQLAlchemy**: SQL toolkit and ORM
- **SQLite**: Lightweight database for local development
- **Pydantic**: Data validation using Python type annotations
- **Uvicorn**: ASGI server

### Frontend
- **React.js**: JavaScript library for building user interfaces
- **TypeScript**: Type-safe JavaScript
- **Axios**: Promise-based HTTP client
- **Tailwind CSS**: Utility-first CSS framework

## 📁 Project Structure

```
career-assessment-dashboard/
├── backend/
│   ├── main.py              # FastAPI application and API endpoints
│   ├── database.py          # Database models and configuration
│   ├── schemas.py           # Pydantic models for data validation
│   └── requirements.txt     # Python dependencies
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── StudentForm.tsx      # Form for adding students
│   │   │   └── StudentDashboard.tsx # Dashboard view
│   │   ├── services/
│   │   │   └── api.ts              # API service layer
│   │   ├── types/
│   │   │   └── index.ts            # TypeScript type definitions
│   │   ├── App.tsx                  # Main application component
│   │   └── index.css                # Global styles with Tailwind
│   ├── package.json
│   └── tailwind.config.js
└── README.md
```

## 🚀 Getting Started

### Prerequisites

- Node.js (v14 or higher)
- Python (v3.8 or higher)
- npm or yarn

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Start the FastAPI server:
   ```bash
   python main.py
   ```

   The backend will be running at `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Start the React development server:
   ```bash
   npm start
   ```

   The frontend will be running at `http://localhost:3000`

## 📡 API Endpoints

### Students

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/students/` | Get all students |
| `GET` | `/students/{id}` | Get a specific student by ID |
| `POST` | `/students/` | Create a new student |
| `DELETE` | `/students/{id}` | Delete a student by ID |

### Example Request

```bash
# Create a new student
curl -X POST "http://localhost:8000/students/" \
     -H "Content-Type: application/json" \
     -d '{
       "name": "John Doe",
       "student_class": "10A",
       "interests": "Mathematics, Physics, Computer Science",
       "aptitude_score": 85.5
     }'
```

## 🎯 Usage

1. **Adding Students**: Use the form on the left side to add new student assessments
2. **Viewing Dashboard**: The right side shows all students with their assessment data
3. **Analytics**: View statistics at the bottom of the dashboard
4. **Deleting Records**: Click the delete button next to any student record

## 🔧 Configuration

### Database

The application uses SQLite by default. The database file (`assessments.db`) will be created automatically in the backend directory.

To switch to PostgreSQL:

1. Install `psycopg2-binary`:
   ```bash
   pip install psycopg2-binary
   ```

2. Update the database URL in `backend/database.py`:
   ```python
   SQLALCHEMY_DATABASE_URL = "postgresql://username:password@localhost/dbname"
   ```

### CORS

CORS is configured to allow requests from `http://localhost:3000`. Update the CORS settings in `backend/main.py` for different frontend URLs.

## 🧪 Testing

### Backend Testing

FastAPI provides automatic interactive documentation at `http://localhost:8000/docs` where you can test all API endpoints.

### Frontend Testing

The frontend includes basic error handling and loading states. You can test the application by:

1. Adding new students through the form
2. Verifying they appear in the dashboard
3. Testing the delete functionality
4. Checking the analytics calculations

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- FastAPI team for the excellent web framework
- React team for the amazing UI library
- Tailwind CSS for the utility-first CSS framework
