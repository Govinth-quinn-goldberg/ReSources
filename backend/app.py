from app import create_app, db
from sqlalchemy import text

app = create_app()

@app.route("/")
def home():
    return {"message": "ReSource API is running!"}

@app.route("/health/db")
def database_check():
    try:
        db.session.execute(text("SELECT 1"))
        return {"database": "Connected successfully!"}
    except Exception as e:
        return {"database": "Connection failed", "error": str(e)}, 500

if __name__ == "__main__":
    app.run(debug=True)