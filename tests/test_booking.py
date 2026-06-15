"""
Booking Tests with Pydantic + Automatic JSON Schema Validation
==============================================================
"""

import pytest
from api_clients.booking_client import BookingClient
from models.booking import BookingCreate, BookingDates, BookingResponse
from utils.exceptions import BookingNotFoundError
from datetime import datetime, timedelta


def get_sample_booking_model() -> BookingCreate:
    """Reusable helper to create valid booking data"""
    today = datetime.now().strftime("%Y-%m-%d")
    tomorrow = (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d")

    return BookingCreate(
        firstname="John",
        lastname="Doe",
        totalprice=180,
        depositpaid=True,
        bookingdates=BookingDates(checkin=today, checkout=tomorrow),
        additionalneeds="Breakfast"
    )


# ==================== TESTS WITH AUTOMATIC VALIDATION ====================

@pytest.mark.booking
@pytest.mark.smoke
def test_create_booking_auto_validation(booking_client: BookingClient):
    """
    Create booking - JSON Schema validation happens automatically inside the client.
    No manual validation call needed.
    """
    booking_data = get_sample_booking_model()
    
    # Validation runs automatically inside create_booking()
    result = booking_client.create_booking(booking_data)
    
    assert isinstance(result, BookingResponse)
    assert result.bookingid > 0
    print(f"\n✅ Created booking ID: {result.bookingid} (Auto-validated with JSON Schema)")


@pytest.mark.booking
def test_get_booking_auto_validation(booking_client: BookingClient):
    """Get booking - Automatic JSON Schema validation inside the client"""
    booking_data = get_sample_booking_model()
    created = booking_client.create_booking(booking_data)
    booking_id = created.bookingid

    # Validation runs automatically
    booking = booking_client.get_booking(booking_id)
    
    assert booking.firstname == "John"
    print(f"\n✅ Retrieved booking {booking_id} (Auto-validated)")


@pytest.mark.booking
@pytest.mark.smoke
def test_full_lifecycle_auto_validation(authenticated_booking_client: BookingClient):
    """
    Full CRUD lifecycle with automatic validation on Create, Get, and Update.
    """
    client = authenticated_booking_client
    booking_data = get_sample_booking_model()

    # Create (auto-validated)
    created = client.create_booking(booking_data)
    booking_id = created.bookingid
    print(f"\n✅ Created: {booking_id}")

    # Update (auto-validated)
    booking_data.firstname = "Jane"
    booking_data.totalprice = 250
    updated = client.update_booking(booking_id, booking_data)
    assert updated.firstname == "Jane"
    print(f"✅ Updated: {booking_id}")

    # Delete
    assert client.delete_booking(booking_id) is True
    print(f"✅ Deleted: {booking_id}")


# ==================== CONTROLLING VALIDATION ====================

@pytest.mark.booking
def test_disable_schema_validation(booking_client: BookingClient):
    """
    Demonstrate how to disable automatic JSON Schema validation
    when needed (e.g., for negative testing or debugging).
    """
    booking_data = get_sample_booking_model()
    
    # Disable automatic validation for this call
    result = booking_client.create_booking(booking_data, validate_schema=False)
    
    assert result is not None
    print("\n✅ Created booking with validation disabled")


@pytest.mark.booking
@pytest.mark.negative
def test_get_nonexistent_booking(booking_client: BookingClient):
    """Negative test - expects BookingNotFoundError"""
    with pytest.raises(BookingNotFoundError):
        booking_client.get_booking(999999999)
    print("✅ Correctly raised BookingNotFoundError")