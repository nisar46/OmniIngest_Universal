# D:\OmniIngest_Universal\Phase_1\patch_sandboxes.py
# Post-ingress patcher to ensure sandboxes are realistic, rich, and perfectly compatible

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

def patch_hospital():
    path = r"D:\OmniIngest_Universal\Phase_1\sandboxes\sandbox_hospital.csv"
    df = pd.read_csv(path)
    
    # 1. Add Discharge Date (between 3 and 15 days after Admission Date)
    discharge_dates = []
    for idx, row in df.iterrows():
        admit_str = str(row["Admission Date"])
        try:
            admit_dt = datetime.strptime(admit_str, "%Y-%m-%d")
        except:
            admit_dt = datetime.now() - timedelta(days=random.randint(10, 50))
        days_admitted = random.randint(3, 15)
        discharge_dt = admit_dt + timedelta(days=days_admitted)
        discharge_dates.append(discharge_dt.strftime("%Y-%m-%d"))
        
    df["Discharge Date"] = discharge_dates
    
    # 2. Add Consent Status (mostly GRANTED, with 10% REVOKED)
    df["Consent Status"] = [random.choice(["GRANTED"] * 9 + ["REVOKED"]) for _ in range(len(df))]
    
    # 3. Inject explicit 30-day Readmission Cases for the demo!
    # Pick 15 patients and duplicate them with admission date within 10-25 days of previous discharge
    readmit_rows = []
    unique_patients = df.head(15).copy()
    for idx, row in unique_patients.iterrows():
        prev_discharge_str = row["Discharge Date"]
        prev_discharge_dt = datetime.strptime(prev_discharge_str, "%Y-%m-%d")
        
        days_before_return = random.randint(5, 25)
        new_admit_dt = prev_discharge_dt + timedelta(days=days_before_return)
        new_discharge_dt = new_admit_dt + timedelta(days=random.randint(2, 10))
        
        new_row = row.copy()
        new_row["Admission Date"] = new_admit_dt.strftime("%Y-%m-%d")
        new_row["Discharge Date"] = new_discharge_dt.strftime("%Y-%m-%d")
        new_row["Billing Amount"] = random.randint(5000, 60000)
        # Random high-risk readmit diagnosis matching minor/major
        new_row["Diagnosis"] = random.choice(["Flu", "COVID-19", "Pneumonia", "Cardiac Arrest"])
        new_row["Consent Status"] = "GRANTED"
        readmit_rows.append(new_row)
        
    df = pd.concat([df, pd.DataFrame(readmit_rows)], ignore_index=True)
    df.to_csv(path, index=False)
    print(f"Patched Hospital Sandbox: {len(df)} records total.")

def patch_pharma():
    path = r"D:\OmniIngest_Universal\Phase_1\sandboxes\sandbox_pharma.csv"
    df = pd.read_csv(path)
    
    # Needs: Visit Date and Consent Status
    visit_dates = []
    base_dt = datetime.now() - timedelta(days=100)
    for i in range(len(df)):
        visit_dt = base_dt + timedelta(days=random.randint(1, 90))
        visit_dates.append(visit_dt.strftime("%Y-%m-%d"))
        
    df["Visit Date"] = visit_dates
    df["Consent Status"] = [random.choice(["GRANTED"] * 9 + ["REVOKED"]) for _ in range(len(df))]
    
    # Rename 'Adverse Event' to 'Adverse Events' and 'Dosage' to 'Dosage Log'
    df = df.rename(columns={
        "Adverse Event": "Adverse Events",
        "Dosage": "Dosage Log"
    })
    
    # Inject a few dosage issues (missed dose deviations)
    dosages = []
    for idx, row in df.iterrows():
        if random.random() < 0.15:
            dosages.append(random.choice(["Missed Dose", "Double Dose", "Skipped Dose"]))
        else:
            dosages.append(str(row["Dosage Log"]))
    df["Dosage Log"] = dosages

    df.to_csv(path, index=False)
    print(f"Patched Pharma Sandbox: {len(df)} records.")

def patch_insurance():
    path = r"D:\OmniIngest_Universal\Phase_1\sandboxes\sandbox_insurance.csv"
    df = pd.read_csv(path)
    
    # Needs: Consent Status
    df["Consent Status"] = [random.choice(["GRANTED"] * 9 + ["REVOKED"]) for _ in range(len(df))]
    
    # Introduce some billing anomalies & duplicate claims
    # Modify some ICD codes to be malformed (no dot) for denial calculations
    icd_codes = []
    for idx, row in df.iterrows():
        code = str(row["ICD Code"])
        if random.random() < 0.1:
            icd_codes.append(code.replace(".", "")) # Malformed
        else:
            icd_codes.append(code)
    df["ICD Code"] = icd_codes
    
    # Let's double bill a few policies to trigger duplicate fraud alerts
    dup_rows = df.head(10).copy()
    df = pd.concat([df, dup_rows], ignore_index=True)

    df.to_csv(path, index=False)
    print(f"Patched Insurance Sandbox: {len(df)} records.")

def patch_diagnostics():
    path = r"D:\OmniIngest_Universal\Phase_1\sandboxes\sandbox_diagnostics.csv"
    df = pd.read_csv(path)
    
    # Needs: Calibration Date, Consent Status
    cal_dates = []
    base_dt = datetime.now() - timedelta(days=200)
    for i in range(len(df)):
        cal_dt = base_dt + timedelta(days=random.randint(1, 180))
        cal_dates.append(cal_dt.strftime("%Y-%m-%d"))
        
    df["Calibration Date"] = cal_dates
    df["Consent Status"] = [random.choice(["GRANTED"] * 9 + ["REVOKED"]) for _ in range(len(df))]
    
    # Let's rename Result Value -> Test Result
    df = df.rename(columns={
        "Result Value": "Test Result",
        "Ref Range": "Reference Range"
    })
    
    df.to_csv(path, index=False)
    print(f"Patched Diagnostics Sandbox: {len(df)} records.")

def patch_govt():
    path = r"D:\OmniIngest_Universal\Phase_1\sandboxes\sandbox_govt.csv"
    df = pd.read_csv(path)
    
    # Headers: Citizen ID,Region,Health Status,Vaccine Status,Date
    # Needs: Region ID, Patient Count, Infectious Symptom, Funding Allocated, Record Date, Consent Status
    df = df.rename(columns={
        "Region": "Region ID",
        "Health Status": "Infectious Symptom",
        "Date": "Record Date"
    })
    
    # Generate Patient Count (between 50 and 500)
    df["Patient Count"] = [random.randint(50, 500) for _ in range(len(df))]
    
    # Generate Funding Allocated (between 10000 and 150000)
    df["Funding Allocated"] = [random.randint(10000, 150000) for _ in range(len(df))]
    
    # Generate Consent Status
    df["Consent Status"] = [random.choice(["GRANTED"] * 9 + ["REVOKED"]) for _ in range(len(df))]

    df.to_csv(path, index=False)
    print(f"Patched Govt Sandbox: {len(df)} records.")

if __name__ == "__main__":
    patch_hospital()
    patch_pharma()
    patch_insurance()
    patch_diagnostics()
    patch_govt()
    print("All sandboxes successfully patched for high-fidelity compliance metrics!")
