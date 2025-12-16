from flask import Flask, render_template, request, jsonify
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')

# Project data
projects = [
    {
        'id': 1,
        'title': 'Guardian Helmet System',
        'category': 'IoT & Safety',
        'description': 'A safety-enhancing wearable device for motorcycle riders integrating IoT sensors and microcontrollers.',
        'features': [
            'Real-time accident detection',
            'Location monitoring',
            'Emergency alert capabilities',
            'Web dashboard for monitoring and data visualization',
            'System configuration interface'
        ],
        'technologies': ['IoT Sensors', 'Microcontrollers', 'Web Dashboard', 'Real-time Monitoring']
    },
    {
        'id': 2,
        'title': 'AI-Powered Attendance System',
        'category': 'AI & Machine Learning',
        'description': 'An automated attendance platform using AI-driven facial recognition technology.',
        'features': [
            'Face detection through camera input',
            'Automatic attendance logging',
            'Proxy attendance prevention',
            'Attendance management dashboard',
            'Real-time monitoring'
        ],
        'technologies': ['OpenCV', 'Machine Learning', 'Facial Recognition', 'Python', 'Dashboard']
    }
]

# Skills data
skills = [
    {
        'category': 'Frontend Development',
        'skill_list': [
            {
                'name': 'HTML, CSS, JavaScript',
                'description': 'Building responsive websites, UI components, animations, and interactive features',
                'details': ['DOM manipulation', 'CSS Grid/Flexbox', 'Modern JS practices']
            },
            {
                'name': 'Angular',
                'description': 'SPA development using components, modules, routing, and services',
                'details': ['REST API integration', 'HttpClient', 'Reactive forms', 'Maintainable architecture']
            }
        ]
    },
    {
        'category': 'Backend Development',
        'skill_list': [
            {
                'name': 'PHP + MySQL',
                'description': 'Backend development, CRUD systems, authentication, and database design',
                'details': ['Optimized queries', 'SQL injection prevention', 'Structured backend logic']
            },
            {
                'name': 'Node.js',
                'description': 'Backend applications with Express.js and RESTful API design',
                'details': ['Express.js', 'Middleware', 'Database integration', 'JWT authentication']
            }
        ]
    },
    {
        'category': 'Design & Prototyping',
        'skill_list': [
            {
                'name': 'UI/UX Prototyping',
                'description': 'User-centered wireframes, layouts, and mockups',
                'details': ['Figma', 'Canva', 'Design principles', 'Visual flow', 'Usability best practices']
            }
        ]
    }
]

@app.route('/')
def index():
    return render_template('index.html', projects=projects, skills=skills)

@app.route('/project/<int:project_id>')
def project_detail(project_id):
    project = next((p for p in projects if p['id'] == project_id), None)
    if project:
        return render_template('project.html', project=project)
    return "Project not found", 404

@app.route('/contact', methods=['POST'])
def contact():
    data = request.get_json()
    # Here you would typically send an email or save to database
    # For now, just return success
    return jsonify({'success': True, 'message': 'Thank you for your message! I will get back to you soon.'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))