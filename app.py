from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
import os
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key')

def get_db_connection():
    """Get database connection"""
    conn = sqlite3.connect('ideahub.db')
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initialize the database with required tables"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS ideas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            author_name TEXT NOT NULL,
            project_title TEXT NOT NULL,
            description TEXT NOT NULL,
            keywords TEXT NOT NULL,
            date_added TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Insert some sample data if table is empty
    cursor.execute('SELECT COUNT(*) FROM ideas')
    if cursor.fetchone()[0] == 0:
        sample_ideas = [
            ('John Doe', 'AI Recipe Generator', 'A web app that generates recipes based on ingredients you have at home using AI.', 'web-development, machine-learning, python'),
            ('Jane Smith', 'Expense Tracker Mobile App', 'A mobile application to track daily expenses with budget alerts and reports.', 'mobile-app, finance, flutter'),
            ('Mike Johnson', 'Smart Plant Watering System', 'IoT system that automatically waters plants based on soil moisture levels.', 'iot, arduino, automation')
        ]
        
        for idea in sample_ideas:
            cursor.execute(
                'INSERT INTO ideas (author_name, project_title, description, keywords) VALUES (?, ?, ?, ?)',
                idea
            )
    
    conn.commit()
    conn.close()

@app.route('/')
def index():
    """Home page - displays all ideas"""
    conn = get_db_connection()
    ideas = conn.execute(
        'SELECT * FROM ideas ORDER BY date_added DESC'
    ).fetchall()
    conn.close()
    return render_template('index.html', ideas=ideas)

@app.route('/add', methods=('GET', 'POST'))
def add_idea():
    """Add new idea page"""
    if request.method == 'POST':
        author_name = request.form['author_name']
        project_title = request.form['project_title']
        description = request.form['description']
        keywords = request.form['keywords']
        
        if not author_name or not project_title or not description or not keywords:
            flash('All fields are required!')
        else:
            conn = get_db_connection()
            conn.execute(
                'INSERT INTO ideas (author_name, project_title, description, keywords) VALUES (?, ?, ?, ?)',
                (author_name, project_title, description, keywords)
            )
            conn.commit()
            conn.close()
            flash('Idea submitted successfully!')
            return redirect(url_for('index'))
    
    return render_template('add_idea.html')

@app.route('/random')
def random_idea():
    """Show a random idea"""
    conn = get_db_connection()
    idea = conn.execute(
        'SELECT * FROM ideas ORDER BY RANDOM() LIMIT 1'
    ).fetchone()
    conn.close()
    
    if idea:
        return render_template('idea_detail.html', idea=idea)
    else:
        flash('No ideas available yet!')
        return redirect(url_for('index'))

@app.route('/idea/<int:idea_id>')
def idea_detail(idea_id):
    """Detailed view of a specific idea"""
    conn = get_db_connection()
    idea = conn.execute(
        'SELECT * FROM ideas WHERE id = ?', (idea_id,)
    ).fetchone()
    conn.close()
    
    if idea is None:
        flash('Idea not found!')
        return redirect(url_for('index'))
        
    return render_template('idea_detail.html', idea=idea)

# Initialize database when app starts
with app.app_context():
    init_db()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)