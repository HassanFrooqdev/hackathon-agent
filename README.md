# AI Campus Admin Agent

A comprehensive AI-powered campus administration system built with FastAPI, React, and MongoDB. This system provides intelligent assistance for managing student records, administrative tasks, and campus operations with built-in security, PII protection, and audit logging.

## 🚀 Features

### Core Functionality
- **AI-Powered Chat Interface**: Intelligent assistant for campus administration queries
- **Student Management**: Complete CRUD operations for student records
- **User Authentication & Authorization**: JWT-based auth with role-based access control
- **Activity Logging**: Comprehensive audit trail of all system activities
- **PII Protection**: Automatic detection and redaction of personally identifiable information
- **Real-time Communication**: WebSocket support for live updates

### Security & Compliance
- **Role-Based Access Control**: Admin, Staff, and Student roles with appropriate permissions
- **PII Redaction**: Automatic detection and masking of sensitive information
- **Rate Limiting**: Protection against API abuse
- **Secure Authentication**: JWT tokens with configurable expiration
- **Activity Monitoring**: Complete audit trail for compliance

### Technical Features
- **RESTful API**: Well-documented FastAPI backend
- **Modern Frontend**: React with TypeScript and Tailwind CSS
- **Database**: MongoDB with proper indexing and relationships
- **Containerization**: Docker and Docker Compose support
- **Production Ready**: Comprehensive logging, error handling, and monitoring

## 🏗️ Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   React Frontend │    │  FastAPI Backend │    │    MongoDB      │
│                 │    │                 │    │                 │
│ • Authentication│◄──►│ • JWT Auth      │◄──►│ • User Data     │
│ • Student Mgmt  │    │ • CRUD APIs     │    │ • Student Records│
│ • Chat Interface│    │ • AI Integration│    │ • Chat History  │
│ • Activity Logs │    │ • PII Redaction │    │ • Activity Logs │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

## 📋 Prerequisites

- **Python 3.11+**
- **Node.js 18+**
- **MongoDB 7.0+**
- **Docker & Docker Compose** (optional)
- **OpenAI API Key**

## 🚀 Quick Start

### Option 1: Docker Compose (Recommended)

1. **Clone and setup environment**:
   ```bash
   git clone <repository-url>
   cd ai-campus-admin-agent
   cp .env.example .env
   cp frontend/.env.example frontend/.env
   ```

2. **Configure environment variables**:
   ```bash
   # Edit .env file
   OPENAI_API_KEY=your_openai_api_key_here
   JWT_SECRET_KEY=your_very_secret_jwt_key_here
   ```

3. **Start all services**:
   ```bash
   docker-compose up -d
   ```

4. **Access the application**:
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs

### Option 2: Manual Setup

#### Backend Setup

1. **Install dependencies**:
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

2. **Start MongoDB**:
   ```bash
   # Using Docker
   docker run -d -p 27017:27017 --name mongodb mongo:7.0
   
   # Or use local MongoDB installation
   mongod --dbpath /path/to/data
   ```

3. **Configure environment**:
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

4. **Start the backend**:
   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

#### Frontend Setup

1. **Install dependencies**:
   ```bash
   cd frontend
   npm install
   # or
   pnpm install
   ```

2. **Configure environment**:
   ```bash
   cp .env.example .env
   # Edit .env with your API URL
   ```

3. **Start the frontend**:
   ```bash
   npm run dev
   # or
   pnpm run dev
   ```

## 🔐 Default Credentials

- **Admin User**: admin@example.com / admin123
- **Student User**: student@example.com / admin123

## 📚 API Documentation

The API is fully documented with OpenAPI/Swagger. Once the backend is running, visit:
- **Interactive Docs**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Key Endpoints

#### Authentication
- `POST /auth/register` - Register new user
- `POST /auth/token` - Login and get JWT token
- `GET /auth/me` - Get current user info

#### Students
- `GET /students` - List all students
- `POST /students` - Create new student
- `GET /students/{id}` - Get student by ID
- `PUT /students/{id}` - Update student
- `DELETE /students/{id}` - Delete student

#### Chat
- `POST /chat` - Send message to AI assistant
- `GET /chat/threads` - Get user's chat threads
- `GET /chat/threads/{id}` - Get messages in thread

#### Activity Logs
- `GET /activity-logs` - Get system activity logs (Admin only)

## 🛠️ Configuration

### Environment Variables

#### Backend (.env)
```env
# MongoDB
MONGO_URI=mongodb://localhost:27017
MONGO_DB_NAME=campus_admin

# OpenAI
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-4o

# JWT
JWT_SECRET_KEY=your_very_secret_jwt_key_here
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=10080

# Features
PII_REDACTION_ENABLED=true
RATE_LIMIT_REQUESTS=100
RATE_LIMIT_TIMESCALE=60
LOG_LEVEL=INFO
```

#### Frontend (.env)
```env
VITE_API_BASE_URL=http://localhost:8000
```

## 🔒 Security Features

### Authentication & Authorization
- JWT-based authentication with configurable expiration
- Role-based access control (Admin, Staff, Student)
- Secure password hashing with bcrypt
- Protected routes and API endpoints

### PII Protection
- Automatic detection of personally identifiable information
- Real-time redaction of sensitive data in chat
- Configurable PII patterns and rules
- Audit trail of redacted content

### Rate Limiting
- Configurable request limits per user
- Protection against API abuse
- Graceful degradation under load

### Activity Monitoring
- Comprehensive logging of all user actions
- Structured logging with correlation IDs
- Real-time activity monitoring
- Exportable audit reports

## 🧪 Testing

### Backend Tests
```bash
cd backend
pytest tests/ -v
```

### Frontend Tests
```bash
cd frontend
npm test
# or
pnpm test
```

### Integration Tests
```bash
# Start all services
docker-compose up -d

# Run integration tests
pytest tests/integration/ -v
```

## 📊 Monitoring & Logging

### Structured Logging
All components use structured JSON logging with:
- Correlation IDs for request tracing
- User context and activity tracking
- Error tracking and alerting
- Performance metrics

### Health Checks
- `/health` endpoint for backend status
- Database connectivity monitoring
- OpenAI API status checking
- Container health checks in Docker

## 🚀 Deployment

### Production Deployment

1. **Environment Setup**:
   ```bash
   # Production environment variables
   export OPENAI_API_KEY=your_production_key
   export JWT_SECRET_KEY=your_production_secret
   export MONGO_URI=your_production_mongodb_uri
   ```

2. **Build and Deploy**:
   ```bash
   # Build production images
   docker-compose -f docker-compose.prod.yml build
   
   # Deploy to production
   docker-compose -f docker-compose.prod.yml up -d
   ```

3. **SSL/TLS Setup**:
   - Configure reverse proxy (nginx/Apache)
   - Set up SSL certificates
   - Update CORS settings

### Scaling Considerations
- Use MongoDB replica sets for high availability
- Implement Redis for session storage
- Set up load balancing for multiple backend instances
- Use CDN for frontend assets

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Guidelines
- Follow PEP 8 for Python code
- Use ESLint and Prettier for JavaScript/TypeScript
- Write comprehensive tests for new features
- Update documentation for API changes
- Follow semantic versioning

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

For support and questions:
- Create an issue on GitHub
- Check the documentation at `/docs`
- Review the API documentation at `/docs` endpoint

## 🔄 Changelog

### v1.0.0 (Initial Release)
- Complete AI-powered campus administration system
- Student management with CRUD operations
- JWT authentication and role-based access control
- PII redaction and security features
- Comprehensive activity logging
- Docker containerization
- Production-ready deployment configuration

## 🙏 Acknowledgments

- FastAPI for the excellent Python web framework
- React and the amazing ecosystem
- MongoDB for flexible document storage
- OpenAI for AI capabilities
- The open-source community for inspiration and tools

