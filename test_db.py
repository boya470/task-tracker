from sqlalchemy import select

from app.database import SessionLocal
from app.models import Task, User

with SessionLocal() as session:
    user = User(email="carol@example.com", password_hash="hash3")
    user.tasks.append(Task(title="Learn SQLAlchemy"))
    session.add(user)
    session.commit()

    stmt = select(Task).where(Task.status == "todo")
    for task in session.scalars(stmt):
        print(task.id, task.title, task.user.email)