from fastapi import APIRouter, status

router = APIRouter(tags=["health"])


@router.get(
    "/health",
    summary="Perform a Health Check",
    status_code=status.HTTP_200_OK,
)
def health_check():
    """
    Perform a Health Check

    This endpoint can be used to verify that the service is up and running.
    """
    return {"status": "ok"}
