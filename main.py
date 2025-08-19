#!/usr/bin/env python3
"""
Weather Data Management Application
Main entry point for the local weather data management app.
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import pandas as pd
import sqlite3
from pathlib import Path

class WeatherApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Weather Data Manager")
        self.root.geometry("800x600")
        
        self.db_path = Path(__file__).parent / "weather.db"
        self.init_database()
        self.create_widgets()
    
    def init_database(self):
        """Initialize SQLite database with weather table"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS weather_data (
                location TEXT,
                date TEXT,
                average_temperature REAL,
                PRIMARY KEY (location, date)
            )
        ''')
        conn.commit()
        conn.close()
    
    def create_widgets(self):
        """Create the main GUI widgets"""
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        title_label = ttk.Label(main_frame, text="Weather Data Manager", 
                               font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        register_btn = ttk.Button(main_frame, text="登録", 
                                 command=self.register_data, width=20)
        register_btn.grid(row=1, column=0, padx=(0, 10), pady=10)
        
        display_btn = ttk.Button(main_frame, text="表示", 
                                command=self.display_data, width=20)
        display_btn.grid(row=1, column=1, padx=(10, 0), pady=10)
        
        self.tree = ttk.Treeview(main_frame, columns=('Location', 'Date', 'Temperature'), 
                                show='headings', height=15)
        self.tree.heading('Location', text='Location')
        self.tree.heading('Date', text='Date')
        self.tree.heading('Temperature', text='Average Temperature (°C)')
        self.tree.grid(row=2, column=0, columnspan=2, pady=20, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        scrollbar = ttk.Scrollbar(main_frame, orient=tk.VERTICAL, command=self.tree.yview)
        scrollbar.grid(row=2, column=2, sticky=(tk.N, tk.S))
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(2, weight=1)
    
    def register_data(self):
        """Handle CSV file selection and data registration"""
        file_path = filedialog.askopenfilename(
            title="Select CSV file",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )
        
        if file_path:
            try:
                df = pd.read_csv(file_path)
                
                required_columns = ['location', 'date', 'average_temperature']
                if not all(col in df.columns for col in required_columns):
                    messagebox.showerror("Error", 
                                       f"CSV must contain columns: {', '.join(required_columns)}")
                    return
                
                conn = sqlite3.connect(self.db_path)
                df.to_sql('weather_data', conn, if_exists='replace', index=False)
                conn.close()
                
                messagebox.showinfo("Success", f"Registered {len(df)} records successfully!")
                self.display_data()  # Refresh display
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to process CSV file: {str(e)}")
    
    def display_data(self):
        """Display registered weather data"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute("SELECT location, date, average_temperature FROM weather_data ORDER BY date")
            data = cursor.fetchall()
            conn.close()
            
            for item in self.tree.get_children():
                self.tree.delete(item)
            
            for row in data:
                self.tree.insert('', 'end', values=row)
                
        except Exception as e:
            messagebox.showerror("Error", f"Failed to display data: {str(e)}")

def main():
    root = tk.Tk()
    app = WeatherApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
