# src/database_core.py
# Universal Database Vault & DPDP Compliant Masking Engine

import sqlite3
import pandas as pd
import json
import os
from sector_config import SECTOR_CONFIGS

DB_PATH = r"D:\OmniIngest_Universal\Phase_1\omniingest_master.db"

class OmniVaultCore:
    def __init__(self):
        self.init_db()

    def init_db(self):
        """Initializes the SQLite Master database schema."""
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS master_vault (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                sector TEXT,
                record_data TEXT,
                ingest_status TEXT,
                status_reason TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()
        conn.close()

    def save_records_bulk(self, records: list, sector: str, ingest_status: list, status_reasons: list):
        """Saves ingested records to the database master vault."""
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        # Clear existing records for simplicity during demo/sandbox runs
        cursor.execute("DELETE FROM master_vault WHERE sector = ?", (sector,))
        
        for idx, record in enumerate(records):
            # Clean record to avoid serialization issues
            clean_rec = {k: str(v) if not pd.isnull(v) else "" for k, v in record.items()}
            cursor.execute("""
                INSERT INTO master_vault (sector, record_data, ingest_status, status_reason)
                VALUES (?, ?, ?, ?)
            """, (sector, json.dumps(clean_rec), ingest_status[idx], status_reasons[idx]))
            
        conn.commit()
        conn.close()

    def get_records(self, sector: str) -> pd.DataFrame:
        """Retrieves and deserializes records for a given sector."""
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("SELECT record_data, ingest_status, status_reason FROM master_vault WHERE sector = ?", (sector,))
        rows = cursor.fetchall()
        conn.close()
        
        if not rows:
            return pd.DataFrame()
            
        records = []
        for row in rows:
            rec = json.loads(row[0])
            rec["Ingest_Status"] = row[1]
            rec["Status_Reason"] = row[2]
            records.append(rec)
            
        return pd.DataFrame(records)

    def hard_delete_all(self, sector: str):
        """Rule 8.3 compliance: Hard deletes all records in the SQL DB for a sector."""
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("DELETE FROM master_vault WHERE sector = ?", (sector,))
        conn.commit()
        conn.close()

    def anonymize_data(self, raw_record: dict, sector: str) -> dict:
        """
        DPDP Rule 8.3 Partial Mask Simulator.
        Masks PII like Patient Name, ABHA ID, Policy No, Subject ID, keeping the structure recognizable.
        e.g., 'Nisar Ahmed' -> 'N***r A***d', 'HOSP1234' -> 'H******4'
        """
        clean = raw_record.copy()
        pii_fields = ["Patient_Name", "Patient Name", "ABHA_ID", "ABHA ID", "Policy_No", "Policy No", "Subject_ID", "Subject ID", "Patient_ID", "Patient ID"]
        
        for key in clean.keys():
            if key in pii_fields:
                val = str(clean[key]).strip()
                if not val or val == "nan" or val == "None":
                    continue
                
                # Check if it has spaces (like full names)
                if " " in val:
                    parts = val.split(" ")
                    masked_parts = []
                    for part in parts:
                        if len(part) <= 2:
                            masked_parts.append(part[0] + "*" * (len(part) - 1))
                        else:
                            masked_parts.append(part[0] + "*" * (len(part) - 2) + part[-1])
                    clean[key] = " ".join(masked_parts)
                else:
                    # Single word or ID
                    if len(val) <= 2:
                        clean[key] = val[0] + "*" * (len(val) - 1)
                    else:
                        clean[key] = val[0] + "*" * (len(val) - 2) + val[-1]
                        
        return clean
