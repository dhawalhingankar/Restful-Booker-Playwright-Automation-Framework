"""
Booking Client - Service Layer for Booking Domain
(With Pydantic + Automatic JSON Schema Validation)
"""

from playwright.sync_api import Playwright, APIResponse
from typing import Optional, Dict, Any, List, Union
from loguru import logger

from api_clients.base_client import BaseClient
from models.booking import BookingCreate, BookingResponse, Booking
from utils.exceptions import (
    BookingCreationError,
    BookingNotFoundError,
    BookingUpdateError,
    BookingDeletionError,
    BookingError
)
from utils.validators import validate_response_with_schema


class BookingClient(BaseClient):
    def __init__(self, playwright: Playwright):
        super().__init__(playwright)

    # ==================== CREATE ====================

    def create_booking(
        self, 
        booking: Union[BookingCreate, Dict],
        validate_schema: bool = True
    ) -> Union[BookingResponse, Dict]:
        try:
            if isinstance(booking, BookingCreate):
                payload = booking.model_dump()
            else:
                payload = booking

            logger.info("Creating new booking")
            response: APIResponse = self.post("/booking", data=payload)
            
            if not response.ok:
                raise BookingCreationError(f"Failed to create booking. Status: {response.status}")

            result = response.json()

            # === JSON Schema Validation ===
            if validate_schema:
                validate_response_with_schema(result, "booking_response_schema.json")

            # Try returning Pydantic model
            try:
                return BookingResponse(**result)
            except Exception:
                return result

        except Exception as e:
            logger.error(f"Error creating booking: {e}")
            if isinstance(e, BookingCreationError):
                raise
            raise BookingCreationError(str(e)) from e

    def create_booking_and_get_id(self, booking: Union[BookingCreate, Dict]) -> int:
        result = self.create_booking(booking)
        if isinstance(result, BookingResponse):
            return result.bookingid
        return result.get("bookingid")

    # ==================== READ ====================

    def get_booking(
        self, 
        booking_id: int,
        validate_schema: bool = True
    ) -> Union[Booking, Dict]:
        try:
            logger.info(f"Fetching booking with ID: {booking_id}")
            response: APIResponse = self.get(f"/booking/{booking_id}")
            
            if response.status == 404:
                raise BookingNotFoundError(f"Booking with ID {booking_id} not found")
            
            if not response.ok:
                raise BookingNotFoundError(f"Failed to get booking {booking_id}")

            data = response.json()

            # === JSON Schema Validation ===
            if validate_schema:
                validate_response_with_schema(data, "booking_response_schema.json")

            try:
                return Booking(**data)
            except Exception:
                return data

        except BookingNotFoundError:
            raise
        except Exception as e:
            logger.error(f"Error fetching booking {booking_id}: {e}")
            raise

    def get_booking_ids(self, params: Optional[Dict] = None) -> List[Dict]:
        response: APIResponse = self.get("/booking", params=params)
        if not response.ok:
            raise BookingError(f"Failed to get booking IDs")
        return response.json()

    # ==================== UPDATE ====================

    def update_booking(
        self, 
        booking_id: int, 
        booking: Union[BookingCreate, Dict],
        validate_schema: bool = True
    ) -> Union[Booking, Dict]:
        try:
            if isinstance(booking, BookingCreate):
                payload = booking.model_dump()
            else:
                payload = booking

            logger.info(f"Updating booking ID: {booking_id}")
            response: APIResponse = self.put(f"/booking/{booking_id}", data=payload)
            
            if not response.ok:
                raise BookingUpdateError(f"Failed to update booking {booking_id}")

            data = response.json()

            # === JSON Schema Validation ===
            if validate_schema:
                validate_response_with_schema(data, "booking_response_schema.json")

            try:
                return Booking(**data)
            except Exception:
                return data

        except Exception as e:
            logger.error(f"Error updating booking {booking_id}: {e}")
            if isinstance(e, BookingUpdateError):
                raise
            raise BookingUpdateError(str(e)) from e

    # ==================== DELETE ====================

    def delete_booking(self, booking_id: int) -> bool:
        try:
            logger.info(f"Deleting booking ID: {booking_id}")
            response: APIResponse = self.delete(f"/booking/{booking_id}")
            
            if response.status == 201:
                logger.success(f"Booking {booking_id} deleted successfully")
                return True
            else:
                raise BookingDeletionError(f"Failed to delete booking {booking_id}")

        except BookingDeletionError:
            raise
        except Exception as e:
            logger.error(f"Error deleting booking {booking_id}: {e}")
            raise BookingDeletionError(str(e)) from e