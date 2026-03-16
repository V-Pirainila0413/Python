from datetime import date  
class Application:
    def __init__(self, app_id, applicant_name,submission_date):
        self.app_id = app_id
        self.applicant_name = applicant_name
        self.submission_date = submission_date
        self.status = "Submitted"
       

    def update_status(self, new_status):
        self.status = new_status

    def check_status(self):
        return self.status



applications = {}


status_list = ["Submitted", "Verified / Checked", "Approved", "Delivered"]



def submit_application(app_id, applicant_name):
    submission_date = date.today()
    app = Application(app_id, applicant_name,submission_date)
    applications[app_id] = app
    print("The application has been submitted successfully!")



def update_status(app_id, new_status):
    if app_id in applications:
        if new_status in status_list:
            applications[app_id].update_status(new_status)
            print("Status has been updated!")
        else:
            print("Invalid status!")
    else:
        print("This application ID does not exist!")



def check_status(app_id):
    if app_id in applications:
        app = applications[app_id]
        print("\n application details:")
        print("application id:", app.app_id)
        print("applicant name:", app.applicant_name)
        print("submission_date:", app.submission_date)
        print("status”:", app.check_status())
    else:
        print("This application ID is not available!")

while True:
    print("\n===== Birth Certificate Application Tracker =====")
    print("1. Submit Application")
    print("2. Update Status")
    print("3. Check Status")
    print("4. Exit")

    choice = input("Your choice: ")

    if choice == "1":
        app_id = input("Application ID: ")
        name = input("Applicant Name: ")
        submit_application(app_id, name)

    elif choice == "2":
        app_id = input("Application ID: ")
        print("Statuses:", status_list)
        new_status = input("New Status: ")
        update_status(app_id, new_status)

    elif choice == "3":
        app_id = input("Application ID: ")
        check_status(app_id)

    elif choice == "4":
        print("Exiting...")
        break  # while loop exit

    else:
        print("Invalid choice!")

