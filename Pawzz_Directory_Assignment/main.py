
import datetime
from data_pipeline import DataSanitizer, VerificationEngine

DATABASE = []
AUDIT_LOGS = []

def process_submission(raw_data):
    print(f"\n--- Processing: {raw_data.get('name')} ---")
    sanitizer = DataSanitizer()
    verifier = VerificationEngine()

    clean_phone = sanitizer.normalize_phone(raw_data.get('phone'))
    if not clean_phone:
        print("❌ REJECTED: Invalid Phone")
        return

    is_dup, dup_id = verifier.detect_duplicate(clean_phone, DATABASE)
    if is_dup:
        print(f"⚠️ DUPLICATE: Merging with ID {dup_id}")
        return

    listing = {
        "id": len(DATABASE) + 1,
        "business_name": raw_data['name'],
        "phone_primary": clean_phone,
        "status": "SANITIZED"
    }

    flags = verifier.check_red_flags(listing)
    if flags:
        print(f"🚩 FLAGGED: {flags}")
        listing['status'] = "NEEDS_FIX"
    else:
        print("✅ CLEAN: Ready for Verification")

    DATABASE.append(listing)

if __name__ == "__main__":
    # Test Cases
    process_submission({"name": "Happy Paws", "phone": "98100-12345"})
    process_submission({"name": "Happy Paws", "phone": "+91 98100 12345"})
    process_submission({"name": "Dog Trainer", "phone": "9999988888"})
