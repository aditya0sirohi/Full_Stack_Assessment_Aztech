# Toll Plaza Dashboard - Backend

A FastAPI-based backend for the Toll Plaza monitoring system. Handles vehicle data, calculates toll fees automatically, and stores records in SQLite.

## Features

✅ **RESTful API** - Clean and simple API endpoints  
✅ **Automatic Fee Calculation** - Toll rates based on vehicle type and government status  
✅ **SQLite Database** - Persistent data storage with auto-initialization  
✅ **CORS Support** - Seamless frontend integration  
✅ **Data Validation** - Pydantic models for request/response validation  
✅ **Timestamp Tracking** - Auto-generated timestamps for each entry  

## Prerequisites

- **Python** 3.9+ - [Download](https://www.python.org/)
- **pip** (comes with Python)
- **SQLite** (included with Python)

## Installation & Setup

### 1. Create Virtual Environment (if not already created)

```powershell
# Create virtual environment
python -m venv test_venv

# Activate it
.\test_venv\Scripts\Activate.ps1
```

### 2. Install Dependencies

```powershell
pip install -r requirements.txt
```

### 3. Run the Server

```powershell
# Using uvicorn
uvicorn backend.main:app --reload

# Or using Python module
python -m uvicorn backend.main:app --reload
```

The API will be available at `http://localhost:8000`

## API Documentation

### Interactive API Docs
Once the server is running, visit:
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

### Endpoints

#### GET `/record`
Fetch all toll records.

**Response:**
```json
[
  {
    "id": 1,
    "vehicle_number": "ABC-1234",
    "vehicle_type": "car",
    "is_government": false,
    "toll_amount": 5.0,
    "status": "Paid",
    "timestamp": "2026-06-07T10:30:45"
  }
]
```

#### POST `/record`
Add a new vehicle entry and automatically calculate toll fee.

**Request Body:**
```json
{
  "vehicle_number": "XYZ-5678",
  "vehicle_type": "truck",
  "is_government": false,
  "status": "Pending"
}
```

**Response:**
```json
{
  "id": 2,
  "vehicle_number": "XYZ-5678",
  "vehicle_type": "truck",
  "is_government": false,
  "toll_amount": 10.0,
  "status": "Pending",
  "timestamp": "2026-06-07T10:31:20"
}
```

## Toll Fee Structure

| Vehicle Type | Fee | Notes |
|---------------|-----|-------|
| Car | $5.00 | Standard passenger vehicle |
| Bike | $2.00 | Motorcycles and scooters |
| Bus | $10.00 | Large commercial vehicles |
| **Government** | $0.00 | Exempted if is_government=true |

## Project Structure

```
backend/
├── main.py              # FastAPI application & endpoints
├── database.py          # SQLite database setup & connection
├── schemas.py           # Pydantic models for validation
├── requirements.txt     # Python dependencies
├── toll_records.db      # SQLite database (auto-created)
└── README.md            # This file
```

## Database Schema

### toll_records Table
```sql
CREATE TABLE toll_records (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    vehicle_number TEXT NOT NULL,
    vehicle_type TEXT NOT NULL,
    is_government BOOLEAN DEFAULT FALSE,
    toll_amount FLOAT NOT NULL,
    status TEXT DEFAULT 'Pending',
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

## Environment Details

**API Configuration:**
- Host: `localhost`
- Port: `8000`
- Database: `toll_records.db` (SQLite)
- CORS: Enabled for all origins

**Python Version:** 3.9+  
**Framework:** FastAPI 0.136+  
**Server:** Uvicorn 0.49+

## Troubleshooting

### Port Already in Use
**Error**: "Address already in use"

**Solution**: Specify a different port
```powershell
uvicorn backend.main:app --reload --port 8001
```

### Module Not Found Errors
**Error**: "ModuleNotFoundError: No module named 'fastapi'"

**Solution**: Ensure virtual environment is activated and dependencies installed
```powershell
.\test_venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Database Connection Error
**Solution**: Database is auto-initialized on first run. If issues persist:
```powershell
# Delete the database and it will be recreated
Remove-Item toll_records.db
```

## Running with Frontend

1. **Start Backend** (from backend directory):
```powershell
.\test_venv\Scripts\Activate.ps1
uvicorn backend.main:app --reload
```

2. **Start Frontend** (from frontend directory in another terminal):
```powershell
npm run dev
```

3. **Access Dashboard**: Open `http://localhost:5173` in your browser

## Tech Stack

- **Framework**: FastAPI 0.136+
- **Database**: SQLite3
- **Server**: Uvicorn 0.49+
- **Validation**: Pydantic 2.13+
- **CORS**: FastAPI Middleware
- **HTTP Client**: Python requests (for testing)

## Dependencies

See [requirements.txt](requirements.txt) for all dependencies:
- fastapi
- uvicorn
- pydantic
- python-multipart

## Testing with cURL

```bash
# Get all records
curl -X GET "http://localhost:8000/record"

# Add new record
curl -X POST "http://localhost:8000/record" \
  -H "Content-Type: application/json" \
  -d '{
    "vehicle_number": "ABC-1234",
    "vehicle_type": "car",
    "is_government": false,
    "status": "Paid"
  }'
```

## Contributing

Contributions are welcome! Please ensure:
1. Code follows PEP 8 standards
2. New features include proper error handling
3. Database migrations are documented

## License

This project is part of the Toll Plaza Monitoring System.
