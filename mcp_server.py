from fastmcp import FastMCP
from db import bookings_col
import uuid
from datetime import datetime

mcp = FastMCP("cab-booking-server")

@mcp.tool()
def book_cab(source: str, destination: str, date: str, user_id: str, cab_type: str = "sedan") -> dict:
    booking_id = str(uuid.uuid4())
    
    booking = {
        "_id": booking_id,
        "user_id": user_id,
        "source": source,
        "destination": destination,
        "date": date,
        "cab_type": cab_type,
        "status": "CONFIRMED",
        "created_at": datetime.utcnow().isoformat()
    }
    
    bookings_col.insert_one(booking)
    
    return {
        "success": True,
        "booking_id": booking_id,
        "message": f"Cab booked from {source} to {destination} on {date}",
        "details": {
            "source": source,
            "destination": destination,
            "date": date,
            "cab_type": cab_type,
            "status": "CONFIRMED"
        }
    }

@mcp.tool()
def get_user_bookings(user_id: str) -> dict:
    bookings = list(bookings_col.find({"user_id": user_id}, {"_id": 0}))
    
    if not bookings:
        return {
            "success": True,
            "bookings": [],
            "message": "No bookings found for this user"
        }
    
    return {
        "success": True,
        "bookings": bookings,
        "count": len(bookings),
        "message": f"Found {len(bookings)} booking(s)"
    }

@mcp.tool()
def cancel_booking(booking_id: str, user_id: str) -> dict:
    booking = bookings_col.find_one({"_id": booking_id, "user_id": user_id})
    
    if not booking:
        return {
            "success": False,
            "message": "Booking not found or does not belong to this user"
        }
    
    if booking["status"] == "CANCELLED":
        return {
            "success": False,
            "message": "Booking is already cancelled"
        }
    
    bookings_col.update_one(
        {"_id": booking_id},
        {"$set": {"status": "CANCELLED", "cancelled_at": datetime.utcnow().isoformat()}}
    )
    
    return {
        "success": True,
        "booking_id": booking_id,
        "message": "Booking cancelled successfully"
    }

if __name__ == "__main__":
    mcp.run()
