from fastapi import APIRouter, Depends
from pydantic.networks import EmailStr

from app.models import Message
from app.utils import generate_test_email, send_email

router = APIRouter(prefix="/utils", tags=["utils"])


@router.post(
    "/test-email/",
    status_code=201,
)
def test_email(email_to: EmailStr) -> Message:
    """Sends a test email to the specified address.

    This endpoint generates and sends a predefined test email. It's useful for
    verifying that the email configuration and sending mechanism are working
    correctly.

    Args:
        email_to: The email address to which the test email will be sent.

    Returns:
        A message indicating that the test email has been sent.
    """
    email_data = generate_test_email(email_to=email_to)
    send_email(
        email_to=email_to,
        subject=email_data.subject,
        html_content=email_data.html_content,
    )
    return Message(message="Test email sent")


@router.get("/health-check/")
async def health_check() -> bool:
    """Performs a health check of the application.

    This endpoint can be used by monitoring services to verify that the
    application is running and responsive.

    Returns:
        Always returns True to indicate the service is healthy.
    """
    return True
