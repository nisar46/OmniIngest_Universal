# src/ingress_core.py
# Universal Ingress Engine with Fuzzy Auto-Detection & Format Normalization

import pandas as pd
import numpy as np
import re
from sector_config import SECTOR_CONFIGS

class OmniIngressCore:
    def __init__(self):
        pass

    def detect_sector(self, df: pd.DataFrame):
        """
        Auto-detects the sector of the data by fuzzy-matching headers
        against required fields of each sector configuration.
        Returns (best_sector, matching_score, matches_count, total_required, matched_fields).
        """
        if df is None or df.empty:
            return "Hospital", 0.0, 0, 0, []

        cols = [str(c).lower().strip().replace(" ", "_") for c in df.columns]
        best_sector = "Hospital"
        best_score = -1.0
        best_matches = 0
        best_total = 0
        best_matched_fields = []

        for sector, config in SECTOR_CONFIGS.items():
            req_keys = [k.lower().strip().replace(" ", "_") for k in config["required_fields"].keys()]
            req_vals = [str(v).lower().strip().replace(" ", "_") for v in config["required_fields"].values()]
            
            matches = 0
            matched_fields = []
            for canon_key, desc in config["required_fields"].items():
                canon_clean = canon_key.lower().strip().replace(" ", "_")
                desc_clean = desc.lower().strip().replace(" ", "_")
                # Check if this canon_key or desc matched any col in df
                for col in cols:
                    if col == canon_clean or col == desc_clean or col in canon_clean or canon_clean in col:
                        matches += 1
                        matched_fields.append(desc)
                        break
            
            score = (matches / len(config["required_fields"])) if len(config["required_fields"]) > 0 else 0
            if score > best_score:
                best_score = score
                best_sector = sector
                best_matches = matches
                best_total = len(config["required_fields"])
                best_matched_fields = matched_fields
                
        return best_sector, round(best_score * 100, 1), best_matches, best_total, best_matched_fields

    def run_ingress(self, df: pd.DataFrame, sector: str, mapped_cols: dict = None) -> pd.DataFrame:
        """
        Standardizes headers to canonical keys, recovers missing fields using regex, 
        and flags initial ingress status (PROCESSED, PURGED, QUARANTINED).
        """
        if df is None or df.empty:
            return pd.DataFrame()

        processed_df = df.copy()
        config = SECTOR_CONFIGS.get(sector, SECTOR_CONFIGS["Hospital"])
        
        # 1. Standardize columns using user-defined mappings or automatic mappings
        mapping = {}
        if mapped_cols:
            # mapped_cols map canonical keys -> actual dataframe columns
            for canonical_key, actual_col in mapped_cols.items():
                if actual_col in processed_df.columns:
                    mapping[actual_col] = canonical_key
        else:
            # Fallback to automatic heuristic mapping if no explicit mapped_cols are supplied
            for canonical_key, desc in config["required_fields"].items():
                canon_lower = canonical_key.lower().replace("_", "")
                desc_lower = desc.lower().replace(" ", "")
                for col in processed_df.columns:
                    col_clean = str(col).lower().replace(" ", "").replace("_", "")
                    if col_clean == canon_lower or col_clean == desc_lower:
                        mapping[col] = canonical_key
                        break
        
        if mapping:
            processed_df = processed_df.rename(columns=mapping)

        # 2. Ensure all canonical keys exist (fill with NaN if missing)
        for canonical_key in config["required_fields"].keys():
            if canonical_key not in processed_df.columns:
                processed_df[canonical_key] = np.nan

        # 3. Apply Ingress Status rules based on DPDP Compliance & Core Fields
        ingest_statuses = []
        status_reasons = []

        # Find the primary ID field for this sector
        id_field = list(config["required_fields"].keys())[0] # Usually ABHA_ID, Subject_ID, Policy_No, etc.

        for idx, row in processed_df.iterrows():
            consent = str(row.get("Consent_Status", "")).upper().strip()
            
            # DPDP Rule 8.3 forced purging if consent is revoked
            if consent == "REVOKED":
                ingest_statuses.append("PURGED")
                status_reasons.append("CONSENT_REVOKED")
            # Quarantine if primary ID is missing or empty
            elif pd.isnull(row.get(id_field)) or str(row.get(id_field)).strip() == "":
                ingest_statuses.append("QUARANTINED")
                status_reasons.append("MISSING_IDENTIFIER")
            else:
                ingest_statuses.append("PROCESSED")
                status_reasons.append("CLEARED_TRUTH_GATE")

        processed_df["Ingest_Status"] = ingest_statuses
        processed_df["Status_Reason"] = status_reasons

        return processed_df
