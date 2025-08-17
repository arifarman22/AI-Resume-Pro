import os
import shutil
from pathlib import Path

def fix_project_structure(root_dir):
    """Reorganize the project structure to follow best practices"""
    
    # Define paths
    paths = {
        'env': Path(root_dir) / 'env',
        'dotenv': Path(root_dir) / '.env',
        'static_css': Path(root_dir) / 'static' / 'css',
        'static_js': Path(root_dir) / 'static' / 'js',
        'templates': Path(root_dir) / 'templates',
        'ai': Path(root_dir) / 'ai'
    }

    # 1. Rename env to .env if it exists
    if paths['env'].exists() and not paths['dotenv'].exists():
        print(f"Renaming {paths['env']} to {paths['dotenv']}")
        paths['env'].rename(paths['dotenv'])

    # 2. Create static subdirectories if they don't exist
    paths['static_css'].mkdir(parents=True, exist_ok=True)
    paths['static_js'].mkdir(parents=True, exist_ok=True)
    paths['templates'].mkdir(exist_ok=True)
    paths['ai'].mkdir(exist_ok=True)

    # 3. Move files to their correct locations
    files_to_move = {
        # Static files
        'styles.css': (root_dir / 'static' / 'styles.css', paths['static_css'] / 'styles.css'),
        'main.js': (root_dir / 'static' / 'main.js', paths['static_js'] / 'main.js'),
        
        # Templates
        'error.html': (root_dir / 'error.html', paths['templates'] / 'error.html'),
        'index.html': (root_dir / 'index.html', paths['templates'] / 'index.html'),
        'result.html': (root_dir / 'result.html', paths['templates'] / 'result.html'),
        
        # AI module
        'generator.py': (root_dir / 'generator.py', paths['ai'] / 'generator.py')
    }

    for file_name, (src, dst) in files_to_move.items():
        if src.exists() and not dst.exists():
            print(f"Moving {src} to {dst}")
            shutil.move(str(src), str(dst))

    # 4. Update references in HTML files
    html_files = [
        paths['templates'] / 'error.html',
        paths['templates'] / 'index.html',
        paths['templates'] / 'result.html'
    ]

    for html_file in html_files:
        if html_file.exists():
            print(f"Updating references in {html_file}")
            with open(html_file, 'r+', encoding='utf-8') as f:
                content = f.read()
                content = content.replace('href="/static/styles.css"', 'href="/static/css/styles.css"')
                content = content.replace('src="/static/main.js"', 'src="/static/js/main.js"')
                f.seek(0)
                f.write(content)
                f.truncate()

    print("Project structure fixed successfully!")
    print("\nFinal structure should look like:")
    print("""
    your_project/
    ├── .env
    ├── .venv/
    ├── ai/
    │   ├── __init__.py
    │   └── generator.py
    ├── static/
    │   ├── css/
    │   │   └── styles.css
    │   └── js/
    │       └── main.js
    ├── templates/
    │   ├── error.html
    │   ├── index.html
    │   └── result.html
    ├── app.py
    ├── config.py
    └── requirements.txt
    """)

if __name__ == "__main__":
    project_root = Path(__file__).parent
    fix_project_structure(project_root)