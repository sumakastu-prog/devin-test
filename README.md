# Weather Data Manager

A local Python application for managing weather temperature data from CSV files.

## Features

- **登録 (Register)**: Select and import CSV files containing weather data
- **表示 (Display)**: View all registered temperature data in a table
- **SQLite Database**: Automatic data storage with upsert functionality
- **CSV Format**: Supports files with columns: location, date, average_temperature

## Usage

1. Install dependencies:
   ```bash
   pip install pandas
   ```

2. Run the application:
   ```bash
   python main.py
   ```

3. Click "登録" to select a CSV file and import data
4. Click "表示" to view registered data

## Sample Data

A sample CSV file is provided in `sample_data/tokyo_temp.csv` with 10 temperature records for testing.

## File Structure

```
weather-app/
├── main.py              # Main application
├── requirements.txt     # Dependencies
├── weather.db          # SQLite database (created automatically)
├── README.md           # This file
└── sample_data/
    └── tokyo_temp.csv  # Sample data
```
