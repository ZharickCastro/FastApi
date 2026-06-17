from sqlalchemy.orm import Session

from models.task_model import Task
from schemas.task_schema import TaskCreate
from repositories.task_repository import TaskRepository


class TaskService:

    def __init__(self, db: Session):
        self.task_repository = TaskRepository(db)

    def create_task(
        self,
        task_data: TaskCreate,
        user_id: int
    ):
        task = Task(
            title=task_data.title,
            description=task_data.description,
            priority=task_data.priority,
            owner_id=user_id
        )

        return self.task_repository.create(task)

    def get_my_tasks(self, user_id: int):
        return self.task_repository.get_by_owner(user_id)