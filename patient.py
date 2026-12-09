class Patient:
    def __init__(self, p_id, name, status):
        self.p_id = p_id
        self.name = name
        self.status = status

    @staticmethod
    def format_patient_status(status):
        if status == 0:
            return "Normal"
        elif status == 1:
            return "Urgent"
        elif status == 2:
            return "Super-Urgent"
        return "Unknown"

    def __str__(self):
        return f"Patient #{self.p_id}: {self.name} with status '{self.format_patient_status(self.status)}'"
    