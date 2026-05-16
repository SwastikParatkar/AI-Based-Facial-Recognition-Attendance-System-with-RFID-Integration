# 🎯 COMPLETE ATTENDANCE SYSTEM - MANUAL RUN GUIDE

## Step 1: Navigate to Python Project Directory
```powershell
cd c:\Intership\ai-rfid-facial-attendance-platform-main\attendence-python
```

## Step 2: Train Students (First Time Only)
### Train Student 1:
```powershell
python train.py prashantsingh
```
- Move your head around when webcam opens
- Wait for 50 samples to be captured
- Press ESC to exit

### Train Student 2:
```powershell
python train.py upendra
```
- Same as above for second student

## Step 3: Run Attendance System
```powershell
python attendance_cam.py 20-04-2026/14:30:00
```

### Controls:
- **C Key** = Capture attendance from current faces
- **D Key** = Done capturing
- **ESC Key** = Exit application

## Step 4: Check Attendance in Database

### Check All Attendance Records:
```powershell
"C:\xampp\mysql\bin\mysql.exe" -u root attendance_by_day -e "SELECT * FROM attendances;"
```

### Check Attendance for Specific Date:
```powershell
"C:\xampp\mysql\bin\mysql.exe" -u root attendance_by_day -e "SELECT * FROM attendances WHERE date='2026-04-20';"
```

### Check All Classes:
```powershell
"C:\xampp\mysql\bin\mysql.exe" -u root attendance_by_day -e "SELECT * FROM classes;"
```

### Check All Students:
```powershell
"C:\xampp\mysql\bin\mysql.exe" -u root attendance_by_day -e "SELECT * FROM students_of_bca;"
```

### Check by Class Name:
```powershell
"C:\xampp\mysql\bin\mysql.exe" -u root attendance_by_day -e "SELECT * FROM attendances WHERE class='BCA';"
```

## Step 5: View via PHP Dashboard
Open browser: http://localhost/AttedenceUpdate/

## Quick Reference
- Database: attendance_by_day
- Class: BCA
- Students: Prashant Singh (Roll 1), Upendra (Roll 2)
- Time Format: DD-MM-YYYY/HH:MM:SS
