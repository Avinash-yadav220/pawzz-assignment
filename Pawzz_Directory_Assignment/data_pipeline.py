
import re
import pandas as pd
from difflib import SequenceMatcher

class DataSanitizer:
    def normalize_phone(self, phone_raw):
        if not phone_raw: return None
        digits = re.sub(r'\D', '', str(phone_raw))
        if len(digits) > 10 and digits.startswith('91'): digits = digits[2:]
        elif len(digits) > 10 and digits.startswith('0'): digits = digits[1:]
        if len(digits) == 10: return f"+91{digits}"
        return None

class VerificationEngine:
    def check_red_flags(self, listing):
        flags = []
        name = listing.get('business_name', '').lower()
        if name in ["vet", "dog trainer", "pet shop"]:
            flags.append("RED_FLAG: Generic Business Name")
        if not listing.get('phone_primary'):
            flags.append("RED_FLAG: Missing Phone Number")
        return flags

    def detect_duplicate(self, new_phone, existing_db):
        for record in existing_db:
            if record['phone_primary'] == new_phone:
                return True, record['id']
        return False, None
