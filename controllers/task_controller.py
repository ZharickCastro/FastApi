from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from config.database import get_db
from dependencies.auth_dependency import get_current_user

from models.user_model import User

from schemas.task_schema import (TaskCreate, TaskResponse)

from services.task_service import TaskService

router = APIRouter(
    prefix="/tasks",
    tags=["Tasks"]
)

@router.post(
    "",
    response_model=TaskResponse,
    status_code=status.HTTP_201_CREATED
)
def create_task(
    task_data: TaskCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    service = TaskService(db)

    return service.create_task(
        task_data,
        current_user.id
    )


@router.get(
    "",
    response_model=list[TaskResponse]
)
def get_my_tasks(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    service = TaskService(db)

    return service.get_my_tasks(
        current_user.id
    )