# AI Complaint Categorizer

def categorize_complaint(text):
    text = text.lower()
    if "road" in text:
        return "Road Issue", "Department of Public Works"
    elif "water" in text:
        return "Water Issue", "Department of Water Supply"
    elif "electricity" in text:
        return "Electricity Issue", "Department of Energy"
    elif "school" in text or "education" in text:
        return "Education Issue", "Department of Education"
    elif "hospital" in text or "health" in text:
        return "Health Issue", "Department of Health Services"
    else:
        return "Other", "General Administration"

# Take complaint from user
complaint_text = input("Please enter your complaint: ")

# Categorize
category, department = categorize_complaint(complaint_text)

# Output
print("\nAI predicts category:", category)
print("Assigned Department:", department)
print("\nYour complaint has been routed successfully. Thank you!")
