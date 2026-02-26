from app import app, db
from models import Show

def seed():
    shows = [
        {"title": "Inside Job", "seasons": 2, "episodes_per_season": 10},
        {"title": "Gravity Falls", "seasons": 2, "episodes_per_season": 20},
        {"title": "The Gifted", "seasons": 2, "episodes_per_season": 13},
        {"title": "The Boys", "seasons": 4, "episodes_per_season": 8},
        {"title": "Invincible", "seasons": 2, "episodes_per_season": 8},
        {"title": "Rick and Morty", "seasons": 7, "episodes_per_season": 10}
    ]

    with app.app_context():
        for s in shows:
            existing = Show.query.filter_by(title=s["title"]).first()
            if not existing:
                show = Show(title=s["title"], seasons=s["seasons"], episodes_per_season=s["episodes_per_season"])
                db.session.add(show)
        db.session.commit()
        print("Database seeded with your favorite shows!")

if __name__ == "__main__":
    seed()
