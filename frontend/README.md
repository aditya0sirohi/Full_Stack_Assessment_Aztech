# Toll Plaza Dashboard - Frontend

A modern React-based frontend for the Toll Plaza monitoring system. Displays vehicle entries, calculates toll fees, and provides filtering capabilities for toll operators.

## Features

✅ **Real-time Vehicle Dashboard** - Live view of all vehicles passing through the toll plaza  
✅ **Automatic Toll Calculation** - Fee calculation based on vehicle type and government status  
✅ **Advanced Filtering** - Search by license plate and filter by vehicle type  
✅ **Responsive Design** - Works seamlessly on desktop and mobile devices  
✅ **Status Tracking** - Monitor payment status (Paid, Pending, Violation)  
✅ **Clean UI** - Modern, intuitive interface with gradient designs  

## Prerequisites

Before running the frontend, make sure you have:
- **Node.js** (v16 or higher) - [Download](https://nodejs.org/)
- **npm** (comes with Node.js)
- **Backend API** running on `http://localhost:8000` (FastAPI server)

## Installation & Setup

### 1. Install Dependencies
```powershell
npm install
```

### 2. Start the Development Server
```powershell
npm run dev
```

The application will start at `http://localhost:5173`

### 3. View the Application
Open your browser and navigate to: `http://localhost:5173`

## Backend Requirements

The frontend expects the FastAPI backend to be running with the following endpoints:

- **GET** `/record` - Fetch all toll records
- **POST** `/record` - Add a new vehicle entry

### Running the Backend

From the backend directory:

```powershell
# Activate the virtual environment
.\test_venv\Scripts\Activate.ps1

# Run the FastAPI server
uvicorn backend.main:app --reload
```

The backend will be available at `http://localhost:8000`

## Project Structure

```
frontend/
├── src/
│   ├── components/
│   │   ├── VehicleForm.jsx      # Form to add new vehicles
│   │   ├── FilterBar.jsx         # Filtering and search
│   │   └── VehicleTable.jsx      # Main vehicle records table
│   ├── services/
│   │   └── api.js               # API communication service
│   ├── App.jsx                  # Main application component
│   ├── App.css                  # App styling
│   ├── index.css                # Global styles
│   └── main.jsx                 # React entry point
├── package.json
└── README.md
```

## Available Scripts

```powershell
# Start development server
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview

# Run ESLint
npm run lint
```

## Features Explained

### Dashboard View
- **License Plate**: Vehicle registration number (clickable/searchable)
- **Vehicle Type**: Car, Bike, or Bus
- **Timestamp**: Date and time the vehicle passed
- **Toll Fee**: Calculated amount in USD
- **Status**: Paid, Pending, or Violation

### Toll Fee Calculation
- **Car**: $5.00
- **Bike**: $2.00
- **Bus**: $10.00
- **Government Vehicles**: $0.00 (exempted)

### Filtering Options
- **License Plate Search**: Type to filter by license plate (case-insensitive)
- **Vehicle Type Filter**: Select from Car, Bike, Bus, or All
- **Clear Filters**: Reset all filters to show all records

## Browser Support

- ✅ Chrome/Brave (Latest)
- ✅ Firefox (Latest)
- ✅ Safari (Latest)
- ✅ Edge (Latest)

## Troubleshooting

### Backend Connection Error
**Error**: "Failed to add vehicle entry. Make sure the backend is running."

**Solution**:
1. Ensure FastAPI backend is running on `http://localhost:8000`
2. Check CORS is enabled in the backend
3. Verify no firewall is blocking localhost connections

### Port Already in Use
**Error**: "Port 5173 is already in use"

**Solution**:
```powershell
# Kill the process using port 5173
Get-Process -Id (Get-NetTCPConnection -LocalPort 5173).OwningProcess | Stop-Process -Force
```

## Tech Stack

- **Framework**: React 19.2
- **Build Tool**: Vite 8.0
- **Styling**: CSS3 with Flexbox/Grid
- **API Communication**: Fetch API
- **State Management**: React Hooks (useState, useEffect)

## Contributing

Contributions are welcome! Please feel free to submit pull requests or create issues for bugs and feature suggestions.

## License

This project is part of the Toll Plaza Monitoring System.

