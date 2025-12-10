from fastapi import APIRouter, Depends, HTTPException, status

from app.schemas import users
from app.services.users import UserNotFound, UsersService, get_user_service

router = APIRouter(prefix="/users", tags=["users"])


@router.post(
    "/",
    response_model=users.UserRead,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new user",
)
async def create_user(
    user_data: users.UserCreate,
    users_service: UsersService = Depends(get_user_service),
) -> users.UserRead:
    return await users_service.create_user(user_data)


@router.get(
    "/{user_id}",
    response_model=users.UserRead,
    status_code=status.HTTP_200_OK,
    summary="Get a user by ID",
    responses={404: {"description": "User not found"}},
)
async def get_user(
    user_id: int,
    users_service: UsersService = Depends(get_user_service),
) -> users.UserRead:
    try:
        return await users_service.get_user(user_id)
    except UserNotFound:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )
