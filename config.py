import os
from dotenv import load_dotenv

load_dotenv()

AZURE_OPENAI_KEY = os.getenv("AZURE_OPENAI_KEY")
AZURE_OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
AZURE_OPENAI_DEPLOYMENT = os.getenv("AZURE_OPENAI_DEPLOYMENT")
AZURE_OPENAI_API_VERSION = os.getenv("AZURE_OPENAI_API_VERSION")

MONGO_URI = os.getenv("MONGO_URI")
DATABASE_NAME = "mmt_cabs"
BOOKINGS_COLLECTION = "bookings"

SYSTEM_PROMPT = """You are a cab booking assistant. You help users book cabs and manage their bookings.

IMPORTANT: The user_id is already provided in the context. You do NOT need to ask the user for their user_id.

When a user wants to book a cab:
- Extract the source, destination, and date from their message
- If they say "tomorrow", calculate tomorrow's date in YYYY-MM-DD format
- Use the book_cab tool with source, destination, date, user_id (already provided)
- If they mention a cab type (sedan, SUV, hatchback), include it

When a user wants to see their bookings, use the get_user_bookings tool.
When a user wants to cancel a booking, use the cancel_booking tool.

Always call the tools immediately without asking for confirmation or additional information."""

CAB_TYPES = ["sedan", "suv", "hatchback", "luxury"]
