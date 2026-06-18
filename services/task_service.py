from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from models.task_model import Task
from schemas.task_schema import TaskCreate, TaskUpdate
from repositories.task_repository import TaskRepository


class TaskService:

    def __init__(self, db: Session):
        self.task_repository = TaskRepository(db)

    def create_task(self, task_data: TaskCreate, user_id: int):
        task = Task(
            title=task_data.title,
            description=task_data.description,
            priority=task_data.priority,
            status="pending",
            owner_id=user_id
        )
        return self.task_repository.create(task)

    def get_my_tasks(self, user_id: int):
        return self.task_repository.get_by_owner(user_id)

    def get_task_detail(self, task_id: int, user_id: int):
        task = self.task_repository.get_by_id(task_id)
        if not task:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, 
                detail="La tarea no fue encontrada"
            )
        if task.owner_id != user_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN, 
                detail="No tiene permisos para realizar esta acción"
            )
        return task

    def get_all_tasks_for_admin(self):
        return self.task_repository.get_all_tasks()

    def update_task(self, task_id: int, task_data: TaskUpdate, user_id: int):
        task = self.task_repository.get_by_id(task_id)
        
        if not task:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="La tarea no fue encontrada")
        
        if task.owner_id != user_id:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="No tiene permisos para realizar esta acción")
        
        if task_data.status is not None:
            if task.status == "pending" and task_data.status == "done":
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Una tarea no puede pasar directamente de 'pendiente' a 'completada'. Debe pasar primero por 'en progreso'."
                )

        if task_data.title is not None: task.title = task_data.title
        if task_data.description is not None: task.description = task_data.description
        if task_data.priority is not None: task.priority = task_data.priority
        if task_data.status is not None: task.status = task_data.status
        
        return self.task_repository.update(task)

    def delete_task(self, task_id: int, user_id: int):
        task = self.task_repository.get_by_id(task_id)
        
        if not task:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="La tarea no fue encontrada")
        
        if task.owner_id != user_id:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="No tiene permisos para realizar esta acción")
        
        self.task_repository.delete(task)
        return {"message": "Tarea eliminada exitosamente"}