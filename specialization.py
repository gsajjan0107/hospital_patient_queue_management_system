from patient import Patient

class Specialization:
    MAX_CAPACITY = 10
    PATIENT_STATUS_NUMBERS = (0, 1, 2)

    def __init__(self, name):
        self.name = name
        self.queue = []
        self.p_id = 0

    def add_new_patient(self, name, status):
        if len(self.queue) >= self.MAX_CAPACITY:
            print(f"Apologies, the queue of Specialization {self.name} is full.")
            return

        if status not in self.PATIENT_STATUS_NUMBERS:
            print("Invalid status. Status should be 0 (normal) or 1 (urgent) or 2 (super-urgent).")
            return

        self.p_id += 1
        new_pat = Patient(self.p_id, name, status)
        self.queue.append(new_pat)
        self.queue.sort(key=lambda x: x.status, reverse=True)
        print(f"{new_pat} added to the queue of Specialization {self.name}.")
        return new_pat

    def get_next_patient(self):
        if not self.queue:
            print(f"The queue of Specialization {self.name} is empty.")
            return

        next_patient = self.queue.pop(0)
        print(f"{next_patient.name}, please go with the Dr. of Specialization {self.name}.")
        return next_patient

    def remove_patient(self, p_id):
        if not self.queue:
            print(f"The queue of Specialization {self.name} is empty.")
            return

        for index, patient in enumerate(self.queue):
            if patient.p_id == p_id:
                removed_patient = self.queue.pop(index)
                print(f"Patient {removed_patient.name} removed from queue of Specialization {self.name}.")
                return removed_patient

        print(f"Patient with id {p_id} not found in Specialization {self.name}.")

    def show_patients(self):
        if not self.queue:
            print(f"The queue of Specialization {self.name} is empty.")
            return

        for patient in self.queue:
            print(patient)

    def __len__(self):
        return len(self.queue)

    def __str__(self):
        return f"\nSpecialization {self.name} -> No. of patients: {len(self)} / {self.MAX_CAPACITY}"
    