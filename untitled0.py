from colorama import Fore, Style, init

# Initialize colorama for colored output in Windows terminal
init(autoreset=True)


def print_banner():
    print(Fore.CYAN + Style.BRIGHT + "╔" + "═" * 78 + "╗")
    print(Fore.CYAN + Style.BRIGHT + "║" + "NATIONAL INSTITUTE OF ENGINEERING & TECHNOLOGY".center(78) + "║")
    print(Fore.CYAN + Style.BRIGHT + "║" + "FIRST-YEAR B.TECH — ATTENDANCE & EXAM ELIGIBILITY PORTAL".center(78) + "║")
    print(Fore.CYAN + Style.BRIGHT + "╚" + "═" * 78 + "╝")


def get_student_info():
    print(Fore.YELLOW + "\n[STEP 1] STUDENT IDENTIFICATION")
    print("-" * 45)

    name = input("Enter Student Name        : ")
    while name == "":
        print(Fore.YELLOW + "  [!] Name cannot be empty. Please try again.")
        name = input("Enter Student Name        : ")

    branch = input("Enter Branch / Department : ")
    while branch == "":
        print(Fore.YELLOW + "  [!] Branch cannot be empty. Please try again.")
        branch = input("Enter Branch / Department : ")

    roll_no = input("Enter Roll Number         : ")
    while roll_no == "":
        print(Fore.YELLOW + "  [!] Roll Number cannot be empty. Please try again.")
        roll_no = input("Enter Roll Number         : ")

    return name, branch, roll_no


def get_valid_number(prompt_message, minimum_value):
    while True:
        user_input = input(prompt_message)
        try:
            number = int(user_input)
            if number < minimum_value:
                print(Fore.YELLOW + f"  [!] Value cannot be less than {minimum_value}. Try again.")
            else:
                return number
        except ValueError:
            print(Fore.YELLOW + "  [!] Invalid entry! Please enter a whole number.")


def calculate_marks(percentage):
    if percentage < 75:
        return 0
    elif percentage < 80:
        return 3
    elif percentage < 85:
        return 4
    else:
        return 5


def get_subject_remark(percentage):
    if percentage >= 90:
        return Fore.GREEN + "Exemplary Attendance (Dean's Appreciation)"
    elif percentage >= 85:
        return Fore.GREEN + "Safe Zone (Full Internal Marks Secured)"
    elif percentage >= 75:
        return Fore.YELLOW + "Borderline Eligible (Attend Regularly)"
    else:
        return Fore.RED + "Critical Shortage (Exam Barred Risk)"


def make_progress_bar(percentage):
    # Creates a 20-block visual bar like [████████████████░░░░]
    filled_blocks = int(percentage / 5)
    empty_blocks = 20 - filled_blocks
    bar = "█" * filled_blocks + "░" * empty_blocks

    if percentage >= 85:
        return Fore.GREEN + "[" + bar + "]" + Style.RESET_ALL
    elif percentage >= 75:
        return Fore.YELLOW + "[" + bar + "]" + Style.RESET_ALL
    else:
        return Fore.RED + "[" + bar + "]" + Style.RESET_ALL


def calculate_85_status(attended, total):
    current_percent = (attended / total) * 100

    if current_percent >= 85:
        skip_count = 0
        while (attended / (total + skip_count + 1)) * 100 >= 85:
            skip_count = skip_count + 1
        return "SKIP", skip_count
    else:
        attend_count = 0
        while ((attended + attend_count) / (total + attend_count)) * 100 < 85:
            attend_count = attend_count + 1
        return "ATTEND", attend_count


def main():
    print_banner()

    # 1. Collect Student Details
    student_name, student_branch, student_roll = get_student_info()

    # 2. Subject List
    subjects = [
        "Physics",
        "Introduction to Electrical and Electronics Engineering",
        "Engineering Graphics",
        "Mathematics",
        "Algorithmic Thinking with Python"
    ]

    # Parallel lists to store records
    total_list = []
    attended_list = []
    percent_list = []
    eligible_list = []
    marks_list = []
    action_type_list = []
    action_count_list = []

    print(Fore.YELLOW + "\n[STEP 2] SUBJECT-WISE CLASS RECORD ENTRY")
    print("-" * 45)

    # 3. Collect and Calculate Data
    for subject in subjects:
        print("\n" + Fore.CYAN + Style.BRIGHT + ">> Subject: " + subject)

        total = get_valid_number("   Total classes conducted : ", 1)
        attended = get_valid_number("   Classes attended        : ", 0)

        while attended > total:
            print(Fore.YELLOW + "   [!] Attended classes cannot exceed total classes!")
            attended = get_valid_number("   Classes attended        : ", 0)

        percentage = (attended / total) * 100

        if percentage >= 75:
            eligibility = "ELIGIBLE"
        else:
            eligibility = "NOT ELIGIBLE"

        marks = calculate_marks(percentage)
        action_type, action_count = calculate_85_status(attended, total)

        total_list.append(total)
        attended_list.append(attended)
        percent_list.append(percentage)
        eligible_list.append(eligibility)
        marks_list.append(marks)
        action_type_list.append(action_type)
        action_count_list.append(action_count)

    # 4. Generate Detailed Official Transcript Output
    print("\n\n" + Fore.CYAN + Style.BRIGHT + "╔" + "═" * 78 + "╗")
    print(Fore.CYAN + Style.BRIGHT + "║" + "OFFICIAL SEMESTER ATTENDANCE TRANSCRIPT".center(78) + "║")
    print(Fore.CYAN + Style.BRIGHT + "╠" + "═" * 78 + "╣")
    print(f"  STUDENT NAME  : {Style.BRIGHT}{student_name}{Style.RESET_ALL}")
    print(f"  ROLL NUMBER   : {Style.BRIGHT}{student_roll}{Style.RESET_ALL}")
    print(f"  DEPARTMENT    : {Style.BRIGHT}{student_branch}{Style.RESET_ALL}")
    print(f"  ACADEMIC YEAR : First Year (Semester I)")
    print(Fore.CYAN + Style.BRIGHT + "╚" + "═" * 78 + "╝")

    overall_attended = 0
    overall_total = 0
    total_marks = 0
    not_eligible_count = 0

    # Track highest and lowest attendance subjects
    highest_percent = -1.0
    highest_subject = ""
    lowest_percent = 101.0
    lowest_subject = ""

    print(Fore.CYAN + Style.BRIGHT + "\n[SECTION A] DETAILED SUBJECT-BY-SUBJECT BREAKDOWN")
    print("=" * 80)

    for i in range(len(subjects)):
        pct = percent_list[i]
        bar = make_progress_bar(pct)
        remark = get_subject_remark(pct)

        print(f"\n{Style.BRIGHT}{i + 1}. {subjects[i]}{Style.RESET_ALL}")
        print(f"   Classes Attended : {attended_list[i]} out of {total_list[i]} classes")
        print(f"   Attendance Graph : {bar}  {Style.BRIGHT}{pct:.2f}%{Style.RESET_ALL}")

        if eligible_list[i] == "ELIGIBLE":
            print(f"   Exam Eligibility : {Fore.GREEN}{Style.BRIGHT}[ ✓ ELIGIBLE FOR SEMESTER EXAM ]{Style.RESET_ALL}")
        else:
            print(f"   Exam Eligibility : {Fore.RED}{Style.BRIGHT}[ ✗ NOT ELIGIBLE (SHORTAGE) ]{Style.RESET_ALL}")
            not_eligible_count = not_eligible_count + 1

        print(f"   Internal Marks   : {Fore.CYAN}{marks_list[i]} / 5 marks{Style.RESET_ALL}")
        print(f"   Faculty Remark   : {remark}")

        if action_type_list[i] == "SKIP":
            if action_count_list[i] == 0:
                print(f"   85% Buffer Plan  : {Fore.YELLOW}Zero buffer left — do not miss the next class!{Style.RESET_ALL}")
            else:
                print(f"   85% Buffer Plan  : {Fore.GREEN}Safe to skip up to {action_count_list[i]} consecutive class(es).{Style.RESET_ALL}")
        else:
            print(f"   85% Recovery Plan: {Fore.YELLOW}Attend the next {action_count_list[i]} consecutive class(es) to hit 85%.{Style.RESET_ALL}")

        print("-" * 80)

        # Update totals
        overall_attended = overall_attended + attended_list[i]
        overall_total = overall_total + total_list[i]
        total_marks = total_marks + marks_list[i]

        # Check for highest and lowest subjects
        if pct > highest_percent:
            highest_percent = pct
            highest_subject = subjects[i]
        if pct < lowest_percent:
            lowest_percent = pct
            lowest_subject = subjects[i]

    # 5. Overall Analytics & Final Verdict Box
    overall_percentage = (overall_attended / overall_total) * 100
    overall_bar = make_progress_bar(overall_percentage)

    print(Fore.CYAN + Style.BRIGHT + "\n[SECTION B] OVERALL SEMESTER PERFORMANCE ANALYTICS")
    print("╔" + "═" * 78 + "╗")
    print(f"  Aggregate Classes  : {overall_attended} / {overall_total} total classes conducted")
    print(f"  Overall Attendance : {overall_bar}  {Style.BRIGHT}{overall_percentage:.2f}%{Style.RESET_ALL}")
    print(f"  Total Marks Earned : {Fore.CYAN}{Style.BRIGHT}{total_marks} / 25 marks{Style.RESET_ALL}")
    print(f"  Strongest Subject  : {Fore.GREEN}{highest_subject} ({highest_percent:.2f}%){Style.RESET_ALL}")
    print(f"  Weakest Subject    : {Fore.YELLOW}{lowest_subject} ({lowest_percent:.2f}%){Style.RESET_ALL}")
    print("╠" + "═" * 78 + "╣")

    if not_eligible_count == 0:
        print(Fore.GREEN + Style.BRIGHT + "  FINAL STATUS: HALL TICKET APPROVED FOR ALL 5 SUBJECTS")
        print(Fore.GREEN + "  Note: Maintain consistency to protect your internal attendance marks.")
    else:
        print(Fore.RED + Style.BRIGHT + f"  FINAL STATUS: CONDITIONAL HOLD ({not_eligible_count} SUBJECT(S) BELOW 75%)")
        print(Fore.RED + "  Note: Report to your Class Advisor immediately regarding attendance shortage.")

    print(Fore.CYAN + Style.BRIGHT + "╚" + "═" * 78 + "╝")
    print("  Generated by Student Attendance Calculator v1.0 | Verified System Output\n")


# Start the program
main()