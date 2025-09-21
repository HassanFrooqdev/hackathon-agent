// MongoDB initialization script
db = db.getSiblingDB('campus_admin');

// Create collections
db.createCollection('users');
db.createCollection('students');
db.createCollection('activity_logs');
db.createCollection('threads');
db.createCollection('messages');

// Create indexes
db.users.createIndex({ "email": 1 }, { unique: true });
db.students.createIndex({ "email": 1 }, { unique: true });
db.students.createIndex({ "student_id": 1 }, { unique: true });
db.students.createIndex({ "department": 1 });
db.activity_logs.createIndex({ "timestamp": 1 });
db.activity_logs.createIndex({ "user_id": 1 });
db.threads.createIndex({ "user_id": 1 });
db.threads.createIndex({ "created_at": 1 });
db.messages.createIndex({ "thread_id": 1 });
db.messages.createIndex({ "created_at": 1 });

// Create default admin user
// Password: admin123 (hashed with bcrypt)
db.users.insertOne({
    email: "admin@example.com",
    hashed_password: "$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj3QJgusgqHG",
    role: "admin",
    is_active: true,
    created_at: new Date(),
    updated_at: new Date()
});

// Create sample student
db.students.insertOne({
    email: "student@example.com",
    hashed_password: "$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj3QJgusgqHG",
    role: "student",
    is_active: true,
    student_id: "S12345678",
    first_name: "Alice",
    last_name: "Smith",
    date_of_birth: new Date("2000-01-15"),
    enrollment_date: new Date("2023-09-01"),
    major: "Computer Science",
    department: "Engineering",
    contact_number: "555-0123",
    address: "123 Campus Drive, University City, UC 12345",
    emergency_contact: "Jane Smith - 555-0124",
    created_at: new Date(),
    updated_at: new Date()
});

print("Database initialized successfully!");

