#!/usr/bin/env python3

import os
from dotenv import load_dotenv
from app import app, db

load_dotenv()

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    
    host = os.environ.get('HOST', '0.0.0.0')
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_ENV') == 'development'
    
    app.run(host=host, port=port, debug=debug)
