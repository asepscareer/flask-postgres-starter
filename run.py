import os
from app import create_app

env_name = os.getenv('FLASK_ENV', 'development')
app = create_app(config_name=env_name)

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    app.run(port=port)
