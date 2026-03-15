-- ================================================================
-- AU SMART CAMPUS ASSISTANT - DATABASE SCHEMA
-- Andhra University
-- MySQL Database Setup Script
-- ================================================================

-- Create Database
CREATE DATABASE IF NOT EXISTS au_smart_campus;
USE au_smart_campus;

-- ================================================================
-- TABLE: locations
-- Stores campus building locations
-- ================================================================

DROP TABLE IF EXISTS locations;
CREATE TABLE locations (
    id INT PRIMARY KEY AUTO_INCREMENT,
    building_name VARCHAR(100) NOT NULL,
    latitude FLOAT NOT NULL,
    longitude FLOAT NOT NULL,
    description TEXT,
    icon VARCHAR(10) DEFAULT '📍',
    color VARCHAR(10) DEFAULT '#667eea',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- Insert Dummy Location Data
INSERT INTO locations (building_name, latitude, longitude, description, icon, color) VALUES
('CSE Block', 17.7285, 83.3210, 'Computer Science & Engineering Department - Houses modern labs, classrooms, and faculty offices', '💻', '#FF6B6B'),
('Central Library', 17.7290, 83.3221, 'Main university library with digital resources, reading halls, and reference sections', '📚', '#4ECDC4'),
('Admin Building', 17.7270, 83.3200, 'Administration office handling admissions, fees, and administrative matters', '🏛️', '#FFE66D'),
('Main Auditorium', 17.7280, 83.3235, 'Primary event venue with 1000+ seating capacity and modern AV equipment', '🎭', '#95E1D3'),
('Sports Complex', 17.7275, 83.3245, 'Indoor & outdoor sports facilities including cricket ground, basketball court, and gymnasium', '🏆', '#DDA0DD'),
('Cafeteria', 17.7282, 83.3218, 'Campus food court with multiple cuisines and dining facilities', '🍽️', '#F0E68C'),
('Physics Block', 17.7278, 83.3215, 'Physics Department with research labs and classrooms', '⚛️', '#87CEEB'),
('Chemistry Block', 17.7273, 83.3225, 'Chemistry Department with modern laboratories', '🧪', '#98FB98'),
('Mathematics Block', 17.7268, 83.3230, 'Mathematics Department and computational research center', '🔢', '#FFB6C1'),
('Examination Hall', 17.7265, 83.3205, 'Central examination center for university exams', '📝', '#E6E6FA');

-- ================================================================
-- TABLE: events
-- Stores university events
-- ================================================================

DROP TABLE IF EXISTS events;
CREATE TABLE events (
    id INT PRIMARY KEY AUTO_INCREMENT,
    event_name VARCHAR(200) NOT NULL,
    event_date DATE NOT NULL,
    event_time TIME,
    location VARCHAR(100),
    description TEXT,
    category ENUM('tech', 'cultural', 'sports', 'academic', 'general') DEFAULT 'general',
    icon VARCHAR(10) DEFAULT '📅',
    color VARCHAR(10) DEFAULT '#667eea',
    registration_link VARCHAR(255),
    max_participants INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- Insert Dummy Event Data
INSERT INTO events (event_name, event_date, event_time, location, description, category, icon, color) VALUES
('Tech Expo 2026', '2026-04-10', '09:00:00', 'Main Auditorium', 'Annual technology project exhibition featuring innovative student projects and industry collaborations', 'tech', '🚀', '#FF6B6B'),
('Cultural Fest', '2026-04-11', '18:00:00', 'Open Grounds', 'Three-day cultural extravaganza featuring music, dance, drama, and art performances', 'cultural', '🎭', '#4ECDC4'),
('AI Workshop', '2026-04-12', '10:00:00', 'CSE Block', 'Hands-on workshop on Artificial Intelligence and Machine Learning fundamentals', 'tech', '🤖', '#FFE66D'),
('Sports Meet', '2026-04-15', '07:00:00', 'Sports Complex', 'Annual inter-department sports competition featuring athletics, team sports, and more', 'sports', '🏆', '#95E1D3'),
('Literary Fest', '2026-04-18', '14:00:00', 'Library Lawn', 'Poetry recitation, debates, creative writing, and quiz competitions', 'cultural', '📖', '#DDA0DD'),
('Hackathon 2026', '2026-04-20', '08:00:00', 'CSE Block', '24-hour coding marathon with exciting prizes and industry mentorship', 'tech', '💻', '#87CEEB'),
('Science Symposium', '2026-04-22', '09:30:00', 'Physics Block', 'Research paper presentations and scientific discussions', 'academic', '🔬', '#98FB98'),
('Alumni Meet', '2026-04-25', '11:00:00', 'Main Auditorium', 'Annual gathering of AU alumni with networking sessions', 'general', '🎓', '#FFB6C1'),
('Robotics Competition', '2026-04-28', '10:00:00', 'CSE Block', 'Inter-college robotics challenge and demonstration', 'tech', '🤖', '#E6E6FA'),
('Environment Day', '2026-06-05', '08:00:00', 'Open Grounds', 'Campus-wide plantation drive and environmental awareness program', 'general', '🌱', '#90EE90');

-- ================================================================
-- TABLE: lost_items
-- Stores lost and found items
-- ================================================================

DROP TABLE IF EXISTS lost_items;
CREATE TABLE lost_items (
    id INT PRIMARY KEY AUTO_INCREMENT,
    item_name VARCHAR(100) NOT NULL,
    description TEXT,
    location VARCHAR(100),
    contact VARCHAR(50) NOT NULL,
    status ENUM('lost', 'found', 'claimed', 'returned') DEFAULT 'lost',
    icon VARCHAR(10) DEFAULT '📦',
    reporter_name VARCHAR(100),
    report_date DATE DEFAULT (CURRENT_DATE),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- Insert Dummy Lost Items Data
INSERT INTO lost_items (item_name, description, location, contact, status, icon, reporter_name, report_date) VALUES
('Wallet', 'Black leather wallet containing ID cards and some cash', 'Library', '9876543210', 'lost', '👛', 'Rahul Kumar', '2026-03-10'),
('Water Bottle', 'Blue steel water bottle with AU logo sticker', 'CSE Block', '9123456789', 'found', '🧴', 'Priya Sharma', '2026-03-12'),
('Calculator', 'Casio FX-991EX scientific calculator', 'Main Auditorium', '9988776655', 'lost', '🔢', 'Amit Patel', '2026-03-11'),
('Umbrella', 'Red folding umbrella with wooden handle', 'Cafeteria', '9876512340', 'found', '☂️', 'Sneha Reddy', '2026-03-13'),
('Notebook', 'Green spiral notebook with physics lecture notes', 'Admin Building', '9123498765', 'lost', '📓', 'Vikram Singh', '2026-03-09'),
('Earphones', 'White wireless earbuds in black case', 'Sports Complex', '9876501234', 'found', '🎧', 'Anjali Nair', '2026-03-14'),
('ID Card', 'AU student ID card - B.Tech CSE', 'Library', '9123412345', 'lost', '🪪', 'Kiran Rao', '2026-03-08'),
('Laptop Charger', 'Dell laptop charger 65W', 'CSE Block', '9988112233', 'found', '🔌', 'Sanjay Verma', '2026-03-15'),
('Watch', 'Silver analog watch with leather strap', 'Main Auditorium', '9876598765', 'lost', '⌚', 'Deepika Joshi', '2026-03-07'),
('Bag', 'Blue backpack with laptop compartment', 'Cafeteria', '9123478901', 'claimed', '🎒', 'Arjun Das', '2026-03-06');

-- ================================================================
-- TABLE: users (for Admin functionality)
-- ================================================================

DROP TABLE IF EXISTS users;
CREATE TABLE users (
    id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(50) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    full_name VARCHAR(100),
    role ENUM('admin', 'moderator', 'user') DEFAULT 'user',
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_login TIMESTAMP
);

-- Insert Default Admin User (password: admin123 - should be hashed in production)
INSERT INTO users (username, password_hash, email, full_name, role) VALUES
('admin', 'admin123_hashed', 'admin@andhrauniversity.edu.in', 'System Administrator', 'admin'),
('moderator', 'mod123_hashed', 'moderator@andhrauniversity.edu.in', 'Content Moderator', 'moderator');

-- ================================================================
-- TABLE: chat_logs (for analytics)
-- ================================================================

DROP TABLE IF EXISTS chat_logs;
CREATE TABLE chat_logs (
    id INT PRIMARY KEY AUTO_INCREMENT,
    session_id VARCHAR(100),
    user_message TEXT,
    bot_response TEXT,
    topic VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ================================================================
-- TABLE: announcements
-- ================================================================

DROP TABLE IF EXISTS announcements;
CREATE TABLE announcements (
    id INT PRIMARY KEY AUTO_INCREMENT,
    title VARCHAR(200) NOT NULL,
    content TEXT NOT NULL,
    priority ENUM('low', 'medium', 'high', 'urgent') DEFAULT 'medium',
    is_active BOOLEAN DEFAULT TRUE,
    start_date DATE,
    end_date DATE,
    created_by INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (created_by) REFERENCES users(id)
);

-- Insert Sample Announcements
INSERT INTO announcements (title, content, priority, start_date, end_date, created_by) VALUES
('Tech Expo Registration Open', 'Register now for Tech Expo 2026! Limited slots available. Contact CSE department for details.', 'high', '2026-03-15', '2026-04-09', 1),
('Library Extended Hours', 'Library will be open till 10PM during exam period (April 1-20).', 'medium', '2026-04-01', '2026-04-20', 1),
('Summer Vacation Notice', 'Summer vacation will be from May 15 to June 15, 2026.', 'low', '2026-05-01', '2026-05-15', 1);

-- ================================================================
-- INDEXES for better performance
-- ================================================================

CREATE INDEX idx_events_date ON events(event_date);
CREATE INDEX idx_events_category ON events(category);
CREATE INDEX idx_lost_items_status ON lost_items(status);
CREATE INDEX idx_lost_items_date ON lost_items(report_date);
CREATE INDEX idx_chat_logs_session ON chat_logs(session_id);
CREATE INDEX idx_announcements_active ON announcements(is_active, start_date, end_date);

-- ================================================================
-- VIEWS for common queries
-- ================================================================

CREATE OR REPLACE VIEW upcoming_events AS
SELECT * FROM events 
WHERE event_date >= CURRENT_DATE 
ORDER BY event_date ASC;

CREATE OR REPLACE VIEW active_lost_items AS
SELECT * FROM lost_items 
WHERE status IN ('lost', 'found')
ORDER BY report_date DESC;

CREATE OR REPLACE VIEW active_announcements AS
SELECT * FROM announcements 
WHERE is_active = TRUE 
  AND (start_date IS NULL OR start_date <= CURRENT_DATE)
  AND (end_date IS NULL OR end_date >= CURRENT_DATE)
ORDER BY priority DESC, created_at DESC;

-- ================================================================
-- COMPLETION MESSAGE
-- ================================================================

SELECT '✅ AU Smart Campus Database Setup Complete!' AS Status;
SELECT CONCAT('📍 Locations: ', COUNT(*)) AS Data FROM locations
UNION ALL
SELECT CONCAT('📅 Events: ', COUNT(*)) FROM events
UNION ALL
SELECT CONCAT('🔍 Lost Items: ', COUNT(*)) FROM lost_items
UNION ALL
SELECT CONCAT('👥 Users: ', COUNT(*)) FROM users
UNION ALL
SELECT CONCAT('📢 Announcements: ', COUNT(*)) FROM announcements;
