from fastapi import HTTPException, status, APIRouter, Depends
import uuid
from src.api.dependencies import get_user_service
from src.service.users import UserService
from src.api.schemas import UserCreateSchema, UserUpdateSchema, UserDetailsSchema

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/", response_model=list[UserDetailsSchema])
def read_users(
    is_blocked: bool | None = None, service: UserService = Depends(get_user_service)
):
    return service.get_users(is_blocked=is_blocked)


@router.get("/{user_id}", response_model=UserDetailsSchema)
def read_user(user_id: uuid.UUID, service: UserService = Depends(get_user_service)):
    return service.get(user_id)


@router.post("/", status_code=status.HTTP_201_CREATED, response_model=UserDetailsSchema)
def create_user(
    user: UserCreateSchema, service: UserService = Depends(get_user_service)
):
    new_user = service.create(**user.model_dump())
    return new_user


@router.patch("/{user_id}")
def update_user(
    user_id: uuid.UUID,
    data: UserUpdateSchema,
    service: UserService = Depends(get_user_service),
):
    return service.update(user_id, **data.model_dump(exclude_unset=True))


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: uuid.UUID, service: UserService = Depends(get_user_service)):
    service.delete(user_id)
