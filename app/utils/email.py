from typing import Any, Dict, List, Optional
from fastapi import HTTPException
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from app.core.config import settings

def send_email(
    email_to: str,
    subject: str,
    html_content: str,
) -> None:
    """
    Send email using SMTP
    """
    # This is a placeholder implementation
    # In production, you would configure actual SMTP settings
    print(f"Sending email to {email_to}")
    print(f"Subject: {subject}")
    print(f"Content: {html_content}")

def send_booking_confirmation(
    email_to: str,
    booking_details: Dict[str, Any],
) -> None:
    """
    Send booking confirmation email
    """
    subject = "Booking Confirmation - Hostel Management System"
    html_content = f"""
    <h2>Booking Confirmation</h2>
    <p>Dear {booking_details.get('user_name')},</p>
    <p>Your booking has been confirmed with the following details:</p>
    <ul>
        <li>Room: {booking_details.get('room_number')}</li>
        <li>Check-in: {booking_details.get('check_in_date')}</li>
        <li>Check-out: {booking_details.get('check_out_date')}</li>
        <li>Total Amount: ${booking_details.get('total_amount')}</li>
    </ul>
    <p>Thank you for choosing our hostel!</p>
    """
    send_email(email_to, subject, html_content)
