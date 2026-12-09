from specialization import Specialization

class OperationsManager:
    def __init__(self):
        self.specs = []

    def show_options(self):
        print("\nMain Menu: ")
        options = [
            "Add a new patient",
            "List all patients",
            "Get next patient",
            "Remove a leaving patient",
            "Exit"
        ]
        for slno, option in enumerate(options, 1):
            print(f"{slno}. {option}")

        return len(options)

    @staticmethod
    def validate_int_input(msg, start=0, end=None):
        while True:
            inp = input(msg)

            if not inp.isdecimal():
                print("Invalid input. Try again!")
                continue

            inp = int(inp)

            if inp < start or (end is not None and inp > end):
                print("Invalid range. Try again!")
                continue

            return inp

    @staticmethod
    def validate_str_input(msg):
        while True:
            inp = input(msg).strip()

            if not inp:
                print("Cannot be empty. Try again!")
                continue
            
            return inp

    def run(self):
        while True:
            no_of_options = self.show_options()
            msg = f'\nEnter your choice (1 - {no_of_options}): '
            choice = self.validate_int_input(msg, 1, no_of_options)

            if choice == 1:
                spec_name = self.validate_str_input("Enter specialization: ")
                patient_name = self.validate_str_input("Enter patient name: ")
                msg = "Enter status ('0' for normal / '1' for urgent / '2' for super urgent): "
                patient_status = self.validate_int_input(msg, 0, 2)

                spec_obj = None
                for spec in self.specs:
                    if spec.name.lower() == spec_name.lower():
                        spec_obj = spec
                        break

                if spec_obj:
                    spec_obj.add_new_patient(patient_name, patient_status)
                else:
                    spec_obj = Specialization(spec_name)
                    patient = spec_obj.add_new_patient(patient_name, patient_status)
                    if patient:
                        self.specs.append(spec_obj)

            elif choice == 2:
                for spec in self.specs:
                    print(spec)
                    spec.show_patients()

            elif choice == 3:
                spec_name = self.validate_str_input("Enter specialization: ")
                for spec in self.specs:
                    if spec.name.lower() == spec_name.lower():
                        spec.get_next_patient()
                        break
                else:
                    print("There is no specialization with this name.")

            elif choice == 4:
                spec_name = self.validate_str_input("Enter specialization: ")
                p_id = self.validate_int_input("Enter patient id: ", 1)
                for spec in self.specs:
                    if spec.name.lower() == spec_name.lower():
                        spec.remove_patient(p_id)
                        break
                else:
                    print("There is no specialization with this name.")

            elif choice == 5:
                break