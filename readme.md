# Christian Ebo - Portfolio Website

A professional portfolio website built with Flask, showcasing projects, skills, and expertise in Web Development and ERD Design.

## Features

- **Responsive Design**: Works seamlessly on desktop, tablet, and mobile devices
- **Modern UI**: Clean and professional interface with smooth animations
- **Project Showcase**: Detailed presentation of capstone projects
- **Skills Section**: Comprehensive display of technical expertise
- **Contact Form**: Interactive contact form for inquiries
- **Fast Loading**: Optimized performance with minimal dependencies

## Tech Stack

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, JavaScript
- **Icons**: Font Awesome
- **Deployment**: Render

## Local Development

1. Clone the repository:
```bash
git clone <your-repo-url>
cd christian-ebo-portfolio
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run the application:
```bash
python app.py
```

5. Open your browser and navigate to `http://localhost:5000`

## Deployment to Render

### Method 1: Using render.yaml (Recommended)

1. Push your code to GitHub
2. Go to [Render Dashboard](https://dashboard.render.com/)
3. Click "New" → "Blueprint"
4. Connect your GitHub repository
5. Render will automatically detect `render.yaml` and configure the service
6. Click "Apply" to deploy

### Method 2: Manual Setup

1. Push your code to GitHub
2. Go to [Render Dashboard](https://dashboard.render.com/)
3. Click "New" → "Web Service"
4. Connect your GitHub repository
5. Configure:
   - **Name**: christian-ebo-portfolio
   - **Environment**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
6. Add environment variable `SECRET_KEY`
7. Click "Create Web Service"

## Customization

### Update Contact Information
Edit contact details in `templates/index.html`

### Add New Projects
Add project data in `app.py` in the projects list

### Modify Colors
Update CSS variables in `static/css/style.css`

## License

Open source and available for personal and commercial use.

---

Built with Flask