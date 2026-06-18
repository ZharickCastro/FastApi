from sqlalchemy.orm import Session
from models.task_model import Task


class TaskRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(self, task: Task):
        self.db.add(task)
        self.db.commit()
        self.db.refresh(task)
        return task

    def get_by_owner(self, owner_id: int):
        return (
            self.db.query(Task)
            .filter(Task.owner_id == owner_id)
            .all()
        )

    def get_by_id(self, task_id: int):
        return (
            self.db.query(Task)
            .filter(Task.id == task_id)
            .first()
        )

    def get_all_tasks(self):
        return self.db.query(Task).all()

    def update(self, task: Task):
        self.db.commit()
        self.db.refresh(task)
        return task

    def delete(self, task: Task):
        self.db.delete(task)
        self.db.commit()