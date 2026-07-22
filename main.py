# main.py

from assistant import ask_clinic_assistant
from parser import parse_patient_response
from router import route_request


def display_response(response):

    status = response.get("status")


    if status == "available_doctors":

        print("\n Available Doctors:\n")


        for doctor in response.get("doctors", []):

            print("=" * 45)

            print(f"👨‍⚕️ Doctor: {doctor['doctor']}")
            print(f"Specialty: {doctor['specialty']}")


            print("\nServices:")

            for service in doctor.get("services", []):

                print(f" - {service}")


            print("\nAvailable Times:")

            for slot in doctor.get("available_slots", []):

                print(f" - {slot}")


            print()



    # ==========================
    # BOOKING SUCCESS
    # ==========================

    elif status == "booked":

        appointment = response.get(
            "appointment",
            {}
        )


        print("\n✅ Appointment Confirmed\n")


        print(
            f"Patient: {appointment.get('name')}"
        )

        print(
            f"Doctor: {appointment.get('doctor')}"
        )

        print(
            f"Date: {appointment.get('date')}"
        )

        print(
            f"Time: {appointment.get('time')}"
        )



    # ==========================
    # OTHER RESPONSES
    # ==========================

    else:

        print("\nAssistant:")

        print(response)



def main():

    print("=" * 50)
    print("🏥 Clinic AI Assistant")
    print("=" * 50)



    while True:

        patient_message = input(
            "\nPatient: "
        )


        if patient_message.lower() == "exit":

            print("\nGoodbye! 👋")

            break



        # 1. LLM understands patient
        ai_response = ask_clinic_assistant(
            patient_message
        )


        print("\nAI Raw Response:")

        print(ai_response)



        # 2. Validate JSON with Pydantic

        patient = parse_patient_response(
            ai_response
        )


        if patient is None:

            print(
                "Unable to understand request."
            )

            continue



        print("\nValidated Data:")

        print(
            patient.model_dump()
        )



        # 3. Route to tools

        action = route_request(
            patient
        )


        print("\nAssistant Action:")


        display_response(
            action
        )



if __name__ == "__main__":

    main()