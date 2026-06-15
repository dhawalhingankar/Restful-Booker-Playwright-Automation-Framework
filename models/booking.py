"""
Pydantic Models for Booking Domain
==================================

Purpose:
This file defines the data structures (schemas) for the Booking API.
Instead of using raw dictionaries everywhere, we now use these models.

Benefits:
- Automatic validation of data
- Clear documentation of what fields exist
- Type safety and better IDE support
- Easier debugging when API responses change
"""

from pydantic import BaseModel, Field
from typing import Optional


class BookingDates(BaseModel):
    """
    Nested model for booking dates.
    This represents the 'bookingdates' object inside a booking.
    """
    checkin: str = Field(
        ..., 
        description="Check-in date in YYYY-MM-DD format"
    )
    checkout: str = Field(
        ..., 
        description="Check-out date in YYYY-MM-DD format"
    )


class BookingCreate(BaseModel):
    """
    Model used when CREATING a new booking (Request Body).
    This is what we send in POST /booking requests.
    """
    firstname: str = Field(
        ..., 
        min_length=2, 
        description="First name of the guest"
    )
    lastname: str = Field(
        ..., 
        min_length=2, 
        description="Last name of the guest"
    )
    totalprice: int = Field(
        ..., 
        gt=0, 
        description="Total price of the booking"
    )
    depositpaid: bool = Field(
        ..., 
        description="Whether the deposit has been paid"
    )
    bookingdates: BookingDates
    additionalneeds: Optional[str] = Field(
        None, 
        description="Any special requirements (optional)"
    )


class Booking(BaseModel):
    """
    Model representing a complete booking.
    Used when we receive booking details in responses.
    """
    firstname: str
    lastname: str
    totalprice: int
    depositpaid: bool
    bookingdates: BookingDates
    additionalneeds: Optional[str] = None


class BookingResponse(BaseModel):
    """
    Response model when a booking is successfully created.
    Contains both the bookingid and the full booking details.
    """
    bookingid: int = Field(..., description="Unique ID of the created booking")
    booking: Booking