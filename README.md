# Maintainable Full Stack Project Structure (FSD-007)

## Folder Structure

```text
student-portal-scaffold/
├── public/                     # ONLY directory exposed to the web server
│   ├── .htaccess
│   └── assets/
│       ├── css/main.css
│       ├── js/app.js
│       └── images/.gitkeep
├── app/                        # Core backend application logic (Private)
│   ├── __init__.py
│   ├── controllers/home_controller.py
│   ├── models/user_model.py
│   └── views/layouts/base.html
├── config/                     # Environment & app settings (Private)
│   ├── settings.py
│   └── .env.example
├── database/                   # Schema & seed scripts (Private)
│   ├── schema.sql
│   └── seeds.sql
├── storage/                    # Logs & uploads (Private)
│   ├── logs/.gitkeep
│   └── uploads/.gitkeep
├── tests/                      # Automated tests (Private)
│   └── test_routes.py
├── run.py
├── requirements.txt
└── README.md
