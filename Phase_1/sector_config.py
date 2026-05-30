# sector_config.py
# Dynamic configurations for the 5-sector Universal health-tech ingress engine

SECTOR_CONFIGS = {
    "Hospital": {
        "title": "Hospital Clinical Operations & Compliance",
        "description": "Handles electronic health records, billing data, readmissions, and DPDP compliance.",
        "sandbox_file": "sandbox_hospital.csv",
        "required_fields": {
            "Patient_Name": "Patient Name",
            "ABHA_ID": "ABHA ID",
            "Billing_Amount": "Billing Amount",
            "Admission_Date": "Admission Date",
            "Discharge_Date": "Discharge Date",
            "Consent_Status": "Consent Status"
        },
        "insight_title": "Executive Revenue Leakage & Compliance Suite",
        "metrics": ["Total Revenue Leakage", "Consent Revocations", "High-Risk Readmissions"],
        "display_name": "🏥 Hospital Operations"
    },
    "Pharma": {
        "title": "Pharmaceutical R&D & Clinical Trial Compliance",
        "description": "Standardizes patient dosage logs, adverse events, protocol deviations, and patient dropouts.",
        "sandbox_file": "sandbox_pharma.csv",
        "required_fields": {
            "Subject_ID": "Subject ID",
            "Dosage_Log": "Dosage Log",
            "Visit_Date": "Visit Date",
            "Adverse_Events": "Adverse Events",
            "Consent_Status": "Consent Status"
        },
        "insight_title": "Clinical Trial Safety & Protocol Adherence",
        "metrics": ["Protocol Deviations", "Active Adverse Events", "Trial Dropout Risks"],
        "display_name": "🧪 Pharma Trials"
    },
    "Insurance": {
        "title": "Health Insurance Claim Audit & Verification",
        "description": "Examines claim records for ICD-10 medical coding validity, denials, and billing integrity.",
        "sandbox_file": "sandbox_insurance.csv",
        "required_fields": {
            "Policy_No": "Policy No",
            "Claim_Amount": "Claim Amount",
            "ICD_Code": "ICD Code",
            "Provider": "Provider",
            "Claim_Date": "Claim Date",
            "Consent_Status": "Consent Status"
        },
        "insight_title": "Claim Denial Prediction & Fraud Audit Center",
        "metrics": ["Claim Denials Predicted", "Provider Fraud Risk Rate", "Financial Audit Saving"],
        "display_name": "🛡️ Health Insurance"
    },
    "Diagnostics": {
        "title": "Diagnostics Lab Quality Control & Operations",
        "description": "Analyzes lab test results, reference ranges, anomalous outcomes, and instrument calibrations.",
        "sandbox_file": "sandbox_diagnostics.csv",
        "required_fields": {
            "Patient_ID": "Patient ID",
            "Test_Name": "Test Name",
            "Test_Result": "Test Result",
            "Reference_Range": "Reference Range",
            "Calibration_Date": "Calibration Date",
            "Consent_Status": "Consent Status"
        },
        "insight_title": "Diagnostics QC & Lab Test Anomalies",
        "metrics": ["Anomalous Results", "Calibration Drift Alerts", "Lab Quality Score"],
        "display_name": "🔬 Diagnostics Labs"
    },
    "Govt": {
        "title": "Government Regional Health Outbreaks & Resource Allocations",
        "description": "Processes regional symptoms, epidemic trends, local patient volume, and underfunded resources.",
        "sandbox_file": "sandbox_govt.csv",
        "required_fields": {
            "Region_ID": "Region ID",
            "Patient_Count": "Patient Count",
            "Infectious_Symptom": "Infectious Symptom",
            "Funding_Allocated": "Funding Allocated",
            "Record_Date": "Record Date",
            "Consent_Status": "Consent Status"
        },
        "insight_title": "Public Health Surveillance & Resource Optimizer",
        "metrics": ["Outbreak Alerts", "Resource Deficit Regions", "Public Health Index"],
        "display_name": "🌐 Govt Public Health"
    }
}
