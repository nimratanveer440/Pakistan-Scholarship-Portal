import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import urllib.request
import io

import sqlite3  

def initialize_database():
    conn = sqlite3.connect('scholarship_portal.db')
    cursor = conn.cursor()
    
    # Create scholarships table if it doesn't exist
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS scholarships (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            province TEXT NOT NULL,
            level TEXT NOT NULL,
            description TEXT NOT NULL
        )
    ''')

    # Create applications table if it doesn't exist
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_name TEXT NOT NULL,
            student_email TEXT NOT NULL,
            scholarship_title TEXT NOT NULL
        )
    ''')

    conn.commit()
    conn.close()

# Call this function at start
initialize_database()


def get_scholarships(filter_province=None, filter_level=None):
    conn = sqlite3.connect('scholarship_portal.db')
    c = conn.cursor()

    query = "SELECT name, province, level, description FROM scholarships WHERE 1=1"
    params = []

    if filter_province:
        query += " AND province = ?"
        params.append(filter_province)

    if filter_level:
        query += " AND level = ?"
        params.append(filter_level)

    c.execute(query, params)
    results = c.fetchall()
    conn.close()
    return results

def initialize_database():
    conn = sqlite3.connect('scholarship_portal.db')
    c = conn.cursor()

    # Create scholarships table
    c.execute('''
        CREATE TABLE IF NOT EXISTS scholarships (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            province TEXT,
            level TEXT,
            description TEXT
        )
    ''')

    # Create applications table
    c.execute('''
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            scholarship_id INTEGER,
            student_name TEXT,
            student_email TEXT,
            status TEXT DEFAULT 'Pending',
            FOREIGN KEY (scholarship_id) REFERENCES scholarships(id)
        )
    ''')

    # Insert default scholarships if table is empty
    c.execute("SELECT COUNT(*) FROM scholarships")
    if c.fetchone()[0] == 0:
        default_scholarships = [
    ("Punjab Educational Endowment Fund (PEEF) Scholarship", "Punjab", "Undergraduate", "Full tuition fee coverage with stipend"),
    ("Punjab Chief Minister Merit Scholarship", "Punjab", "Postgraduate", "Fully funded overseas scholarships"),
    ("PITB Tech Scholarship", "Punjab", "Undergraduate", "Monthly stipend and laptop"),
    ("UHS Need-Based Scholarship", "Punjab", "Undergraduate", "Partial tuition fee waiver"),
    ("GCU Lahore Merit Scholarships", "Punjab", "Postgraduate", "Cash prizes and fee concession"),
    ("Punjab Workers Welfare Board Scholarship", "Punjab", "Undergraduate", "Covers education expenses"),
    ("PU Lahore Financial Aid", "Punjab", "Postgraduate", "Monthly stipend support"),
    ("Fatima Jinnah Medical University Scholarships", "Punjab", "Undergraduate", "Merit and need-based scholarships"),
    ("LUMS NOP Program", "Punjab", "Undergraduate", "Full tuition + hostel support"),
    ("IT University Lahore Merit Scholarships", "Punjab", "Postgraduate", "50% tuition fee waiver"),

    ("Sindh Endowment Fund Scholarship", "Sindh", "Undergraduate", "Partial tuition support"),
    ("HEC Sindh Need-Based Scholarships", "Sindh", "Undergraduate", "Stipend and tuition"),
    ("IBA Karachi Merit Scholarships", "Sindh", "Postgraduate", "Full tuition waiver"),
    ("Dawood University of Engineering Scholarships", "Sindh", "Undergraduate", "Merit and need basis"),
    ("SZABIST Karachi Scholarships", "Sindh", "Postgraduate", "Up to 50% fee concession"),
    ("Sindh Workers Welfare Board Scholarship", "Sindh", "Undergraduate", "Covers education expenses"),
    ("University of Karachi Need-Based Scholarship", "Sindh", "Undergraduate", "Monthly stipend support"),
    ("NED University Merit Scholarship", "Sindh", "Postgraduate", "Full or partial fee waiver"),
    ("LUMHS Jamshoro Scholarships", "Sindh", "Undergraduate", "Scholarships for top students"),
    ("IoBM Karachi Scholarships", "Sindh", "Postgraduate", "Up to 40% fee discount"),
    
    ("KPK Benevolent Fund Scholarship", "KPK", "Undergraduate", "Tuition and stipend"),
    ("HEC KPK Scholarships", "KPK", "Postgraduate", "Higher studies support"),
    ("University of Peshawar Merit Scholarships", "KPK", "Undergraduate", "Cash awards"),
    ("FAST Peshawar Scholarships", "KPK", "Postgraduate", "Fee waiver based on GPA"),
    ("Islamia College Peshawar Need-Based Scholarship", "KPK", "Undergraduate", "Tuition fee waiver"),
    ('KPK Chief Minister Merit Scholarship', 'KPK', 'Undergraduate', 'Top scorers in KPK matriculation exams', 'Full tuition fee and monthly stipend'),
    ('KPK Need-Based Scholarship Program', 'KPK', 'Undergraduate', 'Needy students from KPK', 'Financial assistance covering tuition fees'),
    ('Peshawar University Merit-Based Scholarship', 'KPK', 'Undergraduate', 'Top scorers of Peshawar University', 'Full or partial fee coverage'),
    ('KPK Technical Education Fund', 'KPK', 'Undergraduate', 'Students pursuing technical courses in KPK', 'Monthly stipend for the duration of the course'),
    ('KPK Women Empowerment Scholarship', 'KPK', 'Undergraduate', 'Female students from KPK', 'Full tuition fee and academic support'),

    ("Balochistan Education Endowment Fund", "Balochistan", "Undergraduate", "Financial assistance"),
    ("BUITEMS Financial Aid", "Balochistan", "Undergraduate", "Scholarship for needy students"),
    ("University of Balochistan Scholarships", "Balochistan", "Postgraduate", "Partial fee waiver"),
    ("Sardar Bahadur Khan Women’s University Scholarships", "Balochistan", "Undergraduate", "Merit based awards"),
    ("HEC Balochistan Scholarships", "Balochistan", "Postgraduate", "Study support fund"),
    ('Balochistan Government Merit Scholarship', 'Balochistan', 'Undergraduate', 'Meritorious students from Balochistan', 'Full tuition fee and living stipend'),
    ('Balochistan Need-Based Financial Aid', 'Balochistan', 'Undergraduate', 'Low-income students from Balochistan', 'Tuition fee and monthly allowance'),
    ('Quetta University Merit Scholarship', 'Balochistan', 'Undergraduate', 'Top scorers at Quetta University', 'Partial fee waiver and academic resources'),
    ('Balochistan Medical College Scholarship', 'Balochistan', 'Undergraduate', 'Medical students in Balochistan', 'Tuition fee coverage and stipend'),
    ('Balochistan Girls Education Scholarship', 'Balochistan', 'Undergraduate', 'Female students from rural Balochistan', 'Financial aid and mentorship'),

    ('AJK Presidential Merit Scholarship', 'AJK', 'Undergraduate', 'Top scorers from AJK colleges', 'Full tuition fee and monthly stipend'),
    ('HEC AJK Need-Based Scholarship', 'AJK', 'Undergraduate', 'Needy students of AJK', 'Stipend and tuition support'),
    ('University of AJK Scholarships', 'AJK', 'Postgraduate', 'Meritorious students of UAJK', 'Partial fee waiver'),
    ('AJK Medical Colleges Financial Aid', 'AJK', 'Undergraduate', 'Medical students in AJK', 'Need-based support'),
    ('AJK Technical Education Scholarships', 'AJK', 'Undergraduate', 'Students in technical programs', 'Monthly stipend'),
    ('MoFA Pak-AJK Scholarship Program', 'AJK', 'Postgraduate', 'AJK students in foreign relations or international law', 'Full tuition coverage'),
    ('Mirpur University of Science and Technology Scholarships', 'AJK', 'Undergraduate', 'Top 10% students', 'Fee discount and awards'),
    ('AJK PhD Support Program', 'AJK', 'PhD', 'PhD scholars from AJK', 'Full tuition and research grant'),
    ('Women Education Empowerment Scholarships AJK', 'AJK', 'Undergraduate', 'Female students from rural AJK', 'Financial and academic support'),
    ('Kashmir Council Scholarships', 'AJK', 'Graduate', 'Graduate students with high academic standing', 'Partial tuition waiver'),
]

        c.executemany("INSERT INTO scholarships (name, province, level, description) VALUES (?, ?, ?, ?)", default_scholarships)

    conn.commit()
    conn.close()


conn = sqlite3.connect('scholarship_portal.db')
c = conn.cursor()

c.execute("SELECT * FROM scholarships")
rows = c.fetchall()

for row in rows:
    print(row)

conn.close()

# Scholarships Data
scholarships = [
    # Punjab
    {'title': 'Punjab Educational Endowment Fund (PEEF) Scholarship', 'province': 'Punjab', 'level': 'Undergraduate', 'eligibility': ' ["Above 90%", "80-90%", "70-80%"]''Students from Punjab with 60% marks', 'details': 'Full tuition fee coverage with stipend', 'last_date': '2025-12-31'},
    {'title': 'Punjab Chief Minister Merit Scholarship', 'province': 'Punjab', 'level': 'Postgraduate', 'eligibility': 'Top 5% university students', 'details': 'Fully funded overseas scholarships', 'last_date': '2025-11-15'},
    {'title': 'Punjab Merit Scholarship', 'province': 'Punjab', 'level': 'Undergraduate', 'eligibility': 'Top 10% students from Punjab', 'details': 'Covers tuition fees and other academic expenses', 'last_date': '2025-09-30'},
    {'title': 'Punjab Need-Based Financial Assistance', 'province': 'Punjab', 'level': 'Undergraduate', 'eligibility': 'Needy students from Punjab', 'details': 'Financial aid covering tuition fees', 'last_date': '2025-08-15'},
    {'title': 'Punjab Postgraduate Scholarship Program', 'province': 'Punjab', 'level': 'Postgraduate', 'eligibility': 'Students with 75% or above marks in previous degree', 'details': 'Full tuition fee with research allowance', 'last_date': '2025-10-10'},
    {'title': 'Lahore University of Management Sciences (LUMS) Scholarship', 'province': 'Punjab', 'level': 'Undergraduate', 'eligibility': 'Meritorious students from Punjab', 'details': 'Partial/full tuition fee and stipend', 'last_date': '2025-11-01'},
    {'title': 'National College of Arts (NCA) Merit Scholarship', 'province': 'Punjab', 'level': 'Undergraduate', 'eligibility': 'Top scorers in NCA entrance exam', 'details': 'Full tuition coverage', 'last_date': '2025-10-05'},
    {'title': 'Government College University (GCU) Merit Scholarship', 'province': 'Punjab', 'level': 'Undergraduate', 'eligibility': 'Merit-based for students of GCU', 'details': 'Full tuition coverage', 'last_date': '2025-12-15'},
    {'title': 'Punjab Higher Education Commission (PHEC) Scholarship', 'province': 'Punjab', 'level': 'Undergraduate', 'eligibility': 'Students from Punjab with 65% marks', 'details': 'Full tuition and stipend for four years', 'last_date': '2025-11-30'},
    {'title': 'Fatima Jinnah Women University (FJWU) Merit Scholarship', 'province': 'Punjab', 'level': 'Undergraduate', 'eligibility': 'Top female students', 'details': 'Full tuition coverage', 'last_date': '2025-09-20'},

    # KPK
    {'title': 'KPK Chief Minister Merit Scholarship', 'province': 'KPK', 'level': 'Undergraduate', 'eligibility': 'Top scorers in KPK matriculation exams'' [ "80-90%", "70-80%"]', 'details': 'Full tuition fee and monthly stipend', 'last_date': '2025-09-30'},
    {'title': 'KPK Need-Based Scholarship Program', 'province': 'KPK', 'level': 'Undergraduate', 'eligibility': 'Needy students from KPK'' ["Above 90%", "80-90%", "70-80%"]', 'details': 'Financial assistance covering tuition fees', 'last_date': '2025-10-15'},
    {'title': 'KPK Postgraduate Scholarship', 'province': 'KPK', 'level': 'Postgraduate', 'eligibility': 'Postgraduate students with 70% marks'' ["Above 90%", "80-90%", "70-80%"]', 'details': 'Full tuition coverage for MS/MPhil programs', 'last_date': '2025-11-01'},
    {'title': 'KPK Women’s Empowerment Scholarship', 'province': 'KPK', 'level': 'Undergraduate', 'eligibility': 'Female students from KPK' '["Above 90%", "80-90%", "70-80%"]', 'details': 'Full tuition and stipend for female students', 'last_date': '2025-10-10'},
    {'title': 'KPK Government Scholarship', 'province': 'KPK', 'level': 'Undergraduate', 'eligibility': 'Meritorious students from KPK', 'details': 'Tuition fee waiver and monthly stipend', 'last_date': '2025-08-31'},
    {'title': 'Peshawar University Scholarship', 'province': 'KPK', 'level': 'Undergraduate', 'eligibility': 'Students enrolled at University of Peshawar', 'details': 'Full tuition fee coverage', 'last_date': '2025-09-25'},
    {'title': 'KPK Health Science Scholarship', 'province': 'KPK', 'level': 'Undergraduate', 'eligibility': 'Students pursuing health science degrees', 'details': 'Full fee waiver and stipend', 'last_date': '2025-10-20'},
    {'title': 'University of KPK Merit Scholarship', 'province': 'KPK', 'level': 'Undergraduate', 'eligibility': 'Top 5% students in KPK universities', 'details': 'Full tuition and monthly allowance', 'last_date': '2025-09-15'},
    {'title': 'KPK Engineering Scholarship', 'province': 'KPK', 'level': 'Undergraduate', 'eligibility': 'Engineering students from KPK', 'details': 'Full tuition fee and lab expenses', 'last_date': '2025-12-01'},
    {'title': 'KPK International Scholarship', 'province': 'KPK', 'level': 'Postgraduate', 'eligibility': 'Top students in postgraduate programs', 'details': 'Full funding for international studies', 'last_date': '2025-11-10'},

    # Balochistan
    {'title': 'Balochistan Government Merit Scholarship', 'province': 'Balochistan', 'level': 'Undergraduate', 'eligibility': 'Meritorious students from Balochistan'' ["Above 90%", "80-90%", "70-80%"]', 'details': 'Full tuition fee and living stipend', 'last_date': '2025-08-20'},
    {'title': 'Balochistan Need-Based Financial Aid', 'province': 'Balochistan', 'level': 'Undergraduate', 'eligibility': 'Low-income students from Balochistan'' ["Above 90%", "80-90%", "70-80%"]', 'details': 'Tuition fee and monthly allowance', 'last_date': '2025-09-30'},
    {'title': 'Balochistan Chief Minister Scholarship', 'province': 'Balochistan', 'level': 'Postgraduate', 'eligibility': 'Postgraduate students with 70% marks', 'details': 'Full tuition coverage and research allowance', 'last_date': '2025-12-15'},
    {'title': 'Balochistan Medical Scholarship', 'province': 'Balochistan', 'level': 'Undergraduate', 'eligibility': 'Students from Balochistan pursuing medical degrees'' ["Above 90%", "80-90%", "70-80%"]', 'details': 'Full fee coverage', 'last_date': '2025-10-10'},
    {'title': 'Balochistan Engineering Scholarship', 'province': 'Balochistan', 'level': 'Undergraduate', 'eligibility': 'Top students in engineering programs', 'details': 'Full tuition and lab fee coverage', 'last_date': '2025-09-05'},
    {'title': 'Balochistan Women’s Empowerment Scholarship', 'province': 'Balochistan', 'level': 'Undergraduate', 'eligibility': 'Female students from Balochistan', 'details': 'Full tuition fee and monthly stipend', 'last_date': '2025-10-30'},
    {'title': 'Balochistan Science & Technology Scholarship', 'province': 'Balochistan', 'level': 'Undergraduate', 'eligibility': 'Students pursuing science and tech programs', 'details': 'Full fee waiver', 'last_date': '2025-11-01'},
    {'title': 'Balochistan Social Sciences Scholarship', 'province': 'Balochistan', 'level': 'Undergraduate', 'eligibility': 'Top students in social sciences', 'details': 'Tuition and living allowance', 'last_date': '2025-08-10'},
    {'title': 'Balochistan Agriculture Scholarship', 'province': 'Balochistan', 'level': 'Undergraduate', 'eligibility': 'Students pursuing agriculture studies', 'details': 'Full tuition coverage', 'last_date': '2025-09-15'},
    {'title': 'Balochistan Youth Development Scholarship', 'province': 'Balochistan', 'level': 'Undergraduate', 'eligibility': 'Youth development-related programs', 'details': 'Tuition fee and monthly stipend', 'last_date': '2025-11-10'},

    # AJK
    {'title': 'AJK Higher Education Scholarship', 'province': 'AJK', 'level': 'Undergraduate', 'eligibility': 'Students from AJK with at least 65% marks'' ["Above 90%", "80-90%", "70-80%"]', 'details': 'Full tuition fee and a monthly stipend', 'last_date': '2025-11-10'},
    {'title': 'AJK Chief Minister Scholarship', 'province': 'AJK', 'level': 'Postgraduate', 'eligibility': 'Merit-based for AJK students', 'details': 'Full scholarship for postgraduate programs'' ["Above 90%", "80-90%", "70-80%"]', 'last_date': '2025-12-01'},
    {'title': 'AJK Women’s Education Scholarship', 'province': 'AJK', 'level': 'Undergraduate', 'eligibility': 'Female students from AJK'' ["Above 90%", "80-90%", "70-80%"]', 'details': 'Full tuition and stipend', 'last_date': '2025-09-30'},
    {'title': 'AJK Academic Excellence Scholarship', 'province': 'AJK', 'level': 'Undergraduate', 'eligibility': 'Top scorers in AJK matriculation'' ["Above 90%", "80-90%", "70-80%"]', 'details': 'Full tuition coverage', 'last_date': '2025-10-20'},
    {'title': 'AJK Medical Scholarship', 'province': 'AJK', 'level': 'Undergraduate', 'eligibility': 'Medical students from AJK', 'details': 'Full tuition fee and stipend', 'last_date': '2025-08-15'},
    {'title': 'AJK Engineering Scholarship', 'province': 'AJK', 'level': 'Undergraduate', 'eligibility': 'Engineering students from AJK', 'details': 'Full tuition fee and allowance', 'last_date': '2025-10-25'},
    {'title': 'AJK Postgraduate Research Scholarship', 'province': 'AJK', 'level': 'Postgraduate', 'eligibility': 'Research-based postgraduate students', 'details': 'Full funding for research and tuition', 'last_date': '2025-11-05'},
    {'title': 'AJK Educational Excellence Scholarship', 'province': 'AJK', 'level': 'Undergraduate', 'eligibility': 'Top students with 70% marks', 'details': 'Full tuition coverage', 'last_date': '2025-09-05'},
    {'title': 'AJK Social Sciences Scholarship', 'province': 'AJK', 'level': 'Undergraduate', 'eligibility': 'Top students in social sciences', 'details': 'Full fee waiver', 'last_date': '2025-08-10'},
    {'title': 'AJK Youth Development Scholarship', 'province': 'AJK', 'level': 'Undergraduate', 'eligibility': 'Youth development-oriented programs', 'details': 'Full tuition and living allowance', 'last_date': '2025-10-30'},

    # Sindh
    {'title': 'Sindh Government Merit Scholarship', 'province': 'Sindh', 'level': 'Undergraduate', 'eligibility': 'Top 10% students from Sindh'' ["Above 90%", "80-90%", "70-80%"]', 'details': 'Full tuition fee and a stipend', 'last_date': '2025-10-25'},
    {'title': 'Sindh Chief Minister Merit Scholarship', 'province': 'Sindh', 'level': 'Postgraduate', 'eligibility': 'Top postgraduate students in Sindh'' ["Above 90%", "80-90%", "70-80%"]', 'details': 'Full funding for international studies', 'last_date': '2025-11-05'},
    {'title': 'Sindh Women’s Empowerment Scholarship', 'province': 'Sindh', 'level': 'Undergraduate', 'eligibility': 'Female students from Sindh'' ["Above 90%", "80-90%", "70-80%"]', 'details': 'Full tuition and living stipend', 'last_date': '2025-09-15'},
    {'title': 'Sindh Science & Technology Scholarship', 'province': 'Sindh', 'level': 'Undergraduate', 'eligibility': 'Top students in science and technology programs'' ["Above 90%", "80-90%", "70-80%"]', 'details': 'Full tuition fee coverage', 'last_date': '2025-10-20'},
    {'title': 'Sindh Engineering Scholarship', 'province': 'Sindh', 'level': 'Undergraduate', 'eligibility': 'Engineering students from Sindh', 'details': 'Full tuition coverage', 'last_date': '2025-09-10'},
    {'title': 'Sindh Health Sciences Scholarship', 'province': 'Sindh', 'level': 'Undergraduate', 'eligibility': 'Students pursuing medical and health sciences', 'details': 'Full tuition fee and living stipend', 'last_date': '2025-12-01'},
    {'title': 'Sindh International Scholarship Program', 'province': 'Sindh', 'level': 'Postgraduate', 'eligibility': 'Top postgraduate students in Sindh', 'details': 'Full funding for international programs', 'last_date': '2025-11-25'},
    {'title': 'Sindh Scholarship for Social Sciences', 'province': 'Sindh', 'level': 'Undergraduate', 'eligibility': 'Top students in social sciences programs', 'details': 'Full fee waiver and stipend', 'last_date': '2025-08-31'},
    {'title': 'Sindh Agriculture Scholarship', 'province': 'Sindh', 'level': 'Undergraduate', 'eligibility': 'Students pursuing agriculture-related degrees', 'details': 'Full tuition coverage', 'last_date': '2025-09-20'},
    {'title': 'Sindh University Merit Scholarship', 'province': 'Sindh', 'level': 'Undergraduate', 'eligibility': 'Meritorious students from Sindh universities', 'details': 'Full tuition coverage', 'last_date': '2025-11-15'},

   
    # Punjab - Graduate
    {'title': 'PU Research Scholarship', 'province': 'Punjab', 'level': 'Graduate', 'eligibility': 'Enrolled in research program'' ["Above 90%", "80-90%", "70-80%"]', 'details': 'Monthly stipend and research grant', 'last_date': '2025-11-15'},
    {'title': 'HEC Punjab Fellowship', 'province': 'Punjab', 'level': 'Graduate', 'eligibility': 'Minimum 70% marks'' ["Above 90%", "80-90%", "70-80%"]', 'details': 'Full tuition waiver and books allowance', 'last_date': '2025-09-30'},
    {'title': 'GCU Lahore Postgrad Fund', 'province': 'Punjab', 'level': 'Graduate', 'eligibility': 'Merit + need based'' ["Above 90%", "80-90%", "70-80%"]', 'details': 'Stipend up to Rs. 20,000/month', 'last_date': '2025-10-25'},
    {'title': 'COMSATS Need-Based Grant', 'province': 'Punjab', 'level': 'Graduate', 'eligibility': 'Deserving students'' ["Above 90%", "80-90%", "70-80%"]', 'details': 'Covers tuition fees', 'last_date': '2025-09-10'},
    {'title': 'UET Lahore Graduate Support', 'province': 'Punjab', 'level': 'Graduate', 'eligibility': 'Engineering students', 'details': 'Merit and financial aid', 'last_date': '2025-08-20'},
    {'title': 'Fatima Jinnah Women University Fund', 'province': 'Punjab', 'level': 'Graduate', 'eligibility': 'Women scholars', 'details': 'Tuition + books support', 'last_date': '2025-10-05'},
    {'title': 'Punjab IT Board Research Grant', 'province': 'Punjab', 'level': 'Graduate', 'eligibility': 'IT graduates', 'details': 'Support for innovative projects', 'last_date': '2025-07-15'},
    {'title': 'PITB Women in Tech Scholarship', 'province': 'Punjab', 'level': 'Graduate', 'eligibility': 'Women in CS programs', 'details': 'Stipend and mentorship', 'last_date': '2025-08-01'},
    {'title': 'University of Sargodha Scholarship', 'province': 'Punjab', 'level': 'Graduate', 'eligibility': 'Academic excellence', 'details': 'Full fee coverage', 'last_date': '2025-09-12'},
    {'title': 'LUMS Merit Grant', 'province': 'Punjab', 'level': 'Graduate', 'eligibility': 'High GPA students', 'details': 'Partial tuition waiver', 'last_date': '2025-10-01'},

    # Punjab - PhD
    {'title': 'Punjab HEC Overseas PhD', 'province': 'Punjab', 'level': 'PhD', 'eligibility': 'Minimum CGPA 3.0'' ["Above 90%", "80-90%", "70-80%"]', 'details': 'Fully funded foreign PhD', 'last_date': '2025-12-10'},
    {'title': 'UHS PhD Fellowship', 'province': 'Punjab', 'level': 'PhD', 'eligibility': 'Medical PhD programs'' ["Above 90%", "80-90%", "70-80%"]', 'details': 'Research funding and tuition support', 'last_date': '2025-11-20'},
    {'title': 'LUMS PhD Assistantship', 'province': 'Punjab', 'level': 'PhD', 'eligibility': 'Full-time PhD students'' ["Above 90%", "80-90%", "70-80%"]', 'details': 'Monthly stipend + full fee waiver', 'last_date': '2025-08-30'},
    {'title': 'GCU Lahore PhD Fellowship', 'province': 'Punjab', 'level': 'PhD', 'eligibility': 'Approved research proposal', 'details': 'Research stipend and mentorship', 'last_date': '2025-09-05'},
    {'title': 'COMSATS Doctoral Grant', 'province': 'Punjab', 'level': 'PhD', 'eligibility': 'STEM field PhDs', 'details': 'Tuition and lab funding', 'last_date': '2025-10-22'},
    {'title': 'UET Research Scholar Program', 'province': 'Punjab', 'level': 'PhD', 'eligibility': 'Engineering PhDs', 'details': 'Project-based financial aid', 'last_date': '2025-11-01'},
    {'title': 'HEC-Funded Punjab PhD Support', 'province': 'Punjab', 'level': 'PhD', 'eligibility': 'HEC approved programs', 'details': 'Rs. 50,000 monthly + research aid', 'last_date': '2025-11-30'},
    {'title': 'Punjab Medical Research PhD', 'province': 'Punjab', 'level': 'PhD', 'eligibility': 'Medical and pharma fields', 'details': 'Research and publication support', 'last_date': '2025-12-05'},
    {'title': 'Fatima Jinnah PhD Fund', 'province': 'Punjab', 'level': 'PhD', 'eligibility': 'Women researchers', 'details': 'Tuition and thesis expense support', 'last_date': '2025-10-20'},
    {'title': 'Virtual University Doctoral Grant', 'province': 'Punjab', 'level': 'PhD', 'eligibility': 'Remote PhD programs', 'details': 'Online research aid', 'last_date': '2025-09-25'},

    # Sindh - Graduate
    {'title': 'SSUET Graduate Fellowship', 'province': 'Sindh', 'level': 'Graduate', 'eligibility': 'Engineering students'' ["Above 90%", "80-90%", "70-80%"]', 'details': 'Partial tuition and lab support', 'last_date': '2025-08-18'},
    {'title': 'IBA Karachi Graduate Aid', 'province': 'Sindh', 'level': 'Graduate', 'eligibility': 'Merit and financial need'' ["Above 90%", "80-90%", "70-80%"]', 'details': 'Up to 100% tuition waiver', 'last_date': '2025-10-05'},
    {'title': 'Sindh Education Endowment Fund', 'province': 'Sindh', 'level': 'Graduate', 'eligibility': 'Domicile of Sindh'' ["Above 90%", "80-90%", "70-80%"]', 'details': 'Covers tuition and hostel fee', 'last_date': '2025-09-30'},
    {'title': 'NED University MS Scholarship', 'province': 'Sindh', 'level': 'Graduate', 'eligibility': 'Minimum CGPA 3.2'' ["Above 90%", "80-90%", "70-80%"]', 'details': 'Monthly stipend', 'last_date': '2025-08-20'},
    {'title': 'Dow University Public Health Grant', 'province': 'Sindh', 'level': 'Graduate', 'eligibility': 'Health sciences students', 'details': 'Research and project grant', 'last_date': '2025-09-15'},
    {'title': 'KU Research Support', 'province': 'Sindh', 'level': 'Graduate', 'eligibility': 'Active research projects', 'details': 'Stipend + lab access', 'last_date': '2025-10-10'},
    {'title': 'Sindh HEC Fellowship Program', 'province': 'Sindh', 'level': 'Graduate', 'eligibility': 'Graduate studies in Sindh', 'details': 'Funding and accommodation', 'last_date': '2025-11-01'},
    {'title': 'IBA Need-Based Grant', 'province': 'Sindh', 'level': 'Graduate', 'eligibility': 'Low income families', 'details': 'Tuition assistance and books', 'last_date': '2025-08-10'},
    {'title': 'SZABIST Research Aid', 'province': 'Sindh', 'level': 'Graduate', 'eligibility': 'Enrolled in thesis programs', 'details': 'Research equipment and stipend', 'last_date': '2025-09-28'},
    {'title': 'Dawood Engineering Graduate Fund', 'province': 'Sindh', 'level': 'Graduate', 'eligibility': 'STEM students', 'details': 'Project development funds', 'last_date': '2025-09-08'},

    
    {'title': 'Sindh Endowment Scholarship', 'province': 'Sindh', 'level': 'Graduate', 'eligibility': 'Students from low-income families'' ["Above 90%", "80-90%", "70-80%"]', 'details': 'Tuition fee support for selected universities', 'last_date': '2025-10-01'},
    {'title': 'IBA Karachi Graduate Fellowship', 'province': 'Sindh', 'level': 'Graduate', 'eligibility': 'High-performing students at IBA'' ["Above 90%", "80-90%", "70-80%"]', 'details': 'Tuition waiver and monthly stipend', 'last_date': '2025-09-25'},
    {'title': 'HEC Indigenous PhD Fellowship – Sindh', 'province': 'Sindh', 'level': 'PhD', 'eligibility': 'Sindh domicile and MS/MPhil completed'' ["Above 90%", "80-90%", "70-80%"]', 'details': 'Full PhD tuition and monthly stipend', 'last_date': '2025-11-10'},
    {'title': 'NED University Merit Scholarship', 'province': 'Sindh', 'level': 'Graduate', 'eligibility': 'Top 10% of department', 'details': 'Full tuition waiver', 'last_date': '2025-10-20'},
    {'title': 'Karachi University Research Support Grant', 'province': 'Sindh', 'level': 'PhD', 'eligibility': 'Active PhD research scholars', 'details': 'Monthly stipend and lab funding', 'last_date': '2025-10-15'},
    {'title': 'Mehran University Financial Aid Program', 'province': 'Sindh', 'level': 'Graduate', 'eligibility': 'Needy engineering students', 'details': 'Partial fee waiver', 'last_date': '2025-10-05'},
    {'title': 'SZABIST PhD Scholarship', 'province': 'Sindh', 'level': 'PhD', 'eligibility': 'Students enrolled in PhD programs', 'details': 'Research funding and living stipend', 'last_date': '2025-11-01'},
    {'title': 'Dow University Postgraduate Grant', 'province': 'Sindh', 'level': 'Graduate', 'eligibility': 'Medical graduates', 'details': 'Fee concession and monthly grant', 'last_date': '2025-09-30'},
    {'title': 'Sindh Higher Education Scholarship Program', 'province': 'Sindh', 'level': 'PhD', 'eligibility': 'Enrolled PhD students in Sindh', 'details': 'Full tuition and travel grants', 'last_date': '2025-10-28'},
    {'title': 'LUMHS Jamshoro Graduate Scholarship', 'province': 'Sindh', 'level': 'Graduate', 'eligibility': 'Medical students with merit', 'details': 'Tuition fee reimbursement', 'last_date': '2025-10-18'},


    {'title': 'KPK Benevolent Fund Scholarship', 'province': 'KPK', 'level': 'Graduate', 'eligibility': 'Children of government employees'' ["Above 90%", "80-90%", "70-80%"]', 'details': 'Annual financial aid', 'last_date': '2025-10-01'},
    {'title': 'HEC KPK Indigenous PhD Scholarship', 'province': 'KPK', 'level': 'PhD', 'eligibility': 'MS/MPhil holders from KPK'' ["Above 90%", "80-90%", "70-80%"]', 'details': 'Monthly stipend and research funds', 'last_date': '2025-11-15'},
    {'title': 'University of Peshawar Merit Grant', 'province': 'KPK', 'level': 'Graduate', 'eligibility': 'Top academic performers'' ["Above 90%", "80-90%", "70-80%"]', 'details': 'Full/partial tuition relief', 'last_date': '2025-10-08'},
    {'title': 'UET Peshawar Postgraduate Support', 'province': 'KPK', 'level': 'Graduate', 'eligibility': 'Engineering students', 'details': 'Need and merit-based scholarship', 'last_date': '2025-10-22'},
    {'title': 'Islamia College University PhD Scholarship', 'province': 'KPK', 'level': 'PhD', 'eligibility': 'PhD students in science/social sciences', 'details': 'Research funding and monthly stipend', 'last_date': '2025-11-05'},
    {'title': 'Women University Mardan Graduate Aid', 'province': 'KPK', 'level': 'Graduate', 'eligibility': 'Female students with financial need', 'details': 'Fee concession and laptop support', 'last_date': '2025-09-29'},
    {'title': 'Gomal University PhD Research Grant', 'province': 'KPK', 'level': 'PhD', 'eligibility': 'PhD students conducting field research', 'details': 'Research and travel expenses', 'last_date': '2025-10-30'},
    {'title': 'Abdul Wali Khan University Mardan Graduate Fellowship', 'province': 'KPK', 'level': 'Graduate', 'eligibility': 'High GPA students', 'details': 'Monthly stipend and fee concession', 'last_date': '2025-10-14'},
    {'title': 'Hazara University PhD Scholarship', 'province': 'KPK', 'level': 'PhD', 'eligibility': 'Active PhD candidates', 'details': 'Full tuition and lab expense support', 'last_date': '2025-10-21'},
    {'title': 'KPK Overseas PhD Scholarship Program', 'province': 'KPK', 'level': 'PhD', 'eligibility': 'KPK domiciled students with admission abroad', 'details': 'Fully funded foreign PhD program', 'last_date': '2025-11-12'},


    {'title': 'BEEF Graduate Scholarship', 'province': 'Balochistan', 'level': 'Graduate', 'eligibility': 'Students from Balochistan with 60% marks'' ["Above 90%", "80-90%", "70-80%"]', 'details': 'Monthly stipend and fee waiver', 'last_date': '2025-09-30'},
    {'title': 'HEC Balochistan PhD Overseas Scholarship', 'province': 'Balochistan', 'level': 'PhD', 'eligibility': 'Balochistan domiciled students'' ["Above 90%", "80-90%", "70-80%"]', 'details': 'Fully funded PhD abroad', 'last_date': '2025-11-01'},
    {'title': 'University of Balochistan Merit Aid', 'province': 'Balochistan', 'level': 'Graduate', 'eligibility': 'Top 10% students'' ["Above 90%", "80-90%", "70-80%"]', 'details': 'Tuition fee and hostel funding', 'last_date': '2025-10-10'},
    {'title': 'Lasbela University Graduate Grant', 'province': 'Balochistan', 'level': 'Graduate', 'eligibility': 'Need-based for agriculture students', 'details': 'Monthly scholarship', 'last_date': '2025-10-20'},
    {'title': 'Sardar Bahadur Khan University PhD Aid', 'province': 'Balochistan', 'level': 'PhD', 'eligibility': 'Female PhD candidates', 'details': 'Stipend and tuition coverage', 'last_date': '2025-11-05'},
    {'title': 'Quetta Institute of Medical Sciences Graduate Grant', 'province': 'Balochistan', 'level': 'Graduate', 'eligibility': 'Medical students with merit', 'details': 'Partial scholarship', 'last_date': '2025-09-28'},
    {'title': 'BUITEMS Doctoral Research Grant', 'province': 'Balochistan', 'level': 'PhD', 'eligibility': 'Registered PhD researchers', 'details': 'Research and lab expenses covered', 'last_date': '2025-11-08'},
    {'title': 'HEC Need-Based Graduate Scholarship (Balochistan)', 'province': 'Balochistan', 'level': 'Graduate', 'eligibility': 'Needy students', 'details': 'Full tuition coverage', 'last_date': '2025-10-18'},
    {'title': 'NCEAC PhD Fellowship Balochistan', 'province': 'Balochistan', 'level': 'PhD', 'eligibility': 'IT PhD students', 'details': 'Monthly stipend and research budget', 'last_date': '2025-11-10'},
    {'title': 'Pak-China Education Corridor PhD Scholarship', 'province': 'Balochistan', 'level': 'PhD', 'eligibility': 'Students pursuing PhD in CPEC areas', 'details': 'Fully funded PhD in China', 'last_date': '2025-11-20'},

]





user_applications = []

def admin_login():
    def check_credentials():
        if username_entry.get() == "admin" and password_entry.get() == "admin":
            admin_panel()
            login_window.destroy()
        else:
            messagebox.showerror("Error", "Invalid credentials")

    login_window = tk.Toplevel(root)
    login_window.title("Admin Login")
    login_window.geometry("400x300")

    tk.Label(login_window, text="Username:", font=("Arial", 10, "bold")).pack(pady=5)
    username_entry = tk.Entry(login_window)
    username_entry.pack(pady=5)

    tk.Label(login_window, text="Password:", font=("Arial", 10, "bold")).pack(pady=5)
    password_entry = tk.Entry(login_window, show="*")
    password_entry.pack(pady=5)

    tk.Button(login_window, text="Login", command=check_credentials).pack(pady=30)

def admin_panel():
    admin_window = tk.Toplevel(root)
    admin_window.title("Admin Panel")
    admin_window.geometry("650x400")  # Or another size as needed

    listbox_admin = tk.Listbox(admin_window, width=80)
    listbox_admin.pack(pady=10)

    for sch in scholarships:
        listbox_admin.insert(
            tk.END,
            f"{sch['title']} - {sch['province']} - {sch['level']} - Last Date: {sch['last_date']}"
        )

    # View Applications Section
    tk.Label(admin_window, text="Student Applications", font=("Arial", 12, "bold")).pack(pady=5)
    app_listbox = tk.Listbox(admin_window, width=80, height=10)
    app_listbox.pack()

    if not user_applications:
        app_listbox.insert(tk.END, "No applications received yet.")
    else:
        for app in user_applications:
            app_listbox.insert(
                tk.END,
                f"{app['Full Name']} | {app['Selected Scholarship']} | {app['Province']} | {app['Email']} | {app.get('status', 'Pending')}"
            )

    # Accept/Reject Section
    def update_application_status(action):
        selected_app = app_listbox.curselection()
        if not selected_app:
            messagebox.showwarning("Warning", "Select an application to update status.")
            return

        selected_index = selected_app[0]
        selected_app_data = user_applications[selected_index]
        if "No applications received yet." in selected_app_data:
            messagebox.showwarning("Warning", "No valid application selected.")
            return

        selected_app_data['status'] = action
        app_listbox.delete(selected_index)
        app_listbox.insert(
            selected_index,
            f"{selected_app_data['Full Name']} | {selected_app_data['Selected Scholarship']} | {selected_app_data['Province']} | {selected_app_data['Email']} | {action}"
        )
        messagebox.showinfo("Success", f"Application {action}!")

    # Buttons for Accept/Reject
    tk.Button(admin_window, text="Accept", command=lambda: update_application_status('Accepted')).pack(pady=5)
    tk.Button(admin_window, text="Reject", command=lambda: update_application_status('Rejected')).pack(pady=5)

 

    # Edit Scholarship Section
    def edit_scholarship():
        selected_scholarship = listbox_admin.curselection()
        if not selected_scholarship:
            messagebox.showwarning("Warning", "Select a scholarship to edit.")
            return
        selected_index = selected_scholarship[0]
        selected_scholarship_data = scholarships[selected_index]

        edit_window = tk.Toplevel(admin_window)
        edit_window.title(f"Edit Scholarship: {selected_scholarship_data['title']}")
        

        tk.Label(edit_window, text="Title:").pack(pady=5)
        title_entry = tk.Entry(edit_window)
        title_entry.insert(tk.END, selected_scholarship_data['title'])
        title_entry.pack(pady=5)

        tk.Label(edit_window, text="Province:").pack(pady=5)
        province_entry = tk.Entry(edit_window)
        province_entry.insert(tk.END, selected_scholarship_data['province'])
        province_entry.pack(pady=5)

        tk.Label(edit_window, text="Level:").pack(pady=5)
        level_entry = tk.Entry(edit_window)
        level_entry.insert(tk.END, selected_scholarship_data['level'])
        level_entry.pack(pady=5)

        tk.Label(edit_window, text="Eligibility:").pack(pady=5)
        eligibility_entry = tk.Entry(edit_window)
        eligibility_entry.insert(tk.END, selected_scholarship_data['eligibility'])
        eligibility_entry.pack(pady=5)

        tk.Label(edit_window, text="Details:").pack(pady=5)
        details_entry = tk.Entry(edit_window)
        details_entry.insert(tk.END, selected_scholarship_data['details'])
        details_entry.pack(pady=5)

        tk.Label(edit_window, text="Last Date:").pack(pady=5)
        last_date_entry = tk.Entry(edit_window)
        last_date_entry.insert(tk.END, selected_scholarship_data['last_date'])
        last_date_entry.pack(pady=5)
      
        def save_changes():
            selected_scholarship_data['title'] = title_entry.get()
            selected_scholarship_data['province'] = province_entry.get()
            selected_scholarship_data['level'] = level_entry.get()
            selected_scholarship_data['eligibility'] = eligibility_entry.get()
            selected_scholarship_data['details'] = details_entry.get()
            selected_scholarship_data['last_date'] = last_date_entry.get()
            listbox_admin.delete(selected_index)
            listbox_admin.insert(selected_index, f"{selected_scholarship_data['title']} - {selected_scholarship_data['province']} - {selected_scholarship_data['level']} - Last Date: {selected_scholarship_data['last_date']}")
            messagebox.showinfo("Success", "Scholarship details updated!")
            edit_window.destroy()

        tk.Button(edit_window, text="Save Changes", command=save_changes).pack(pady=10)

    tk.Button(admin_window, text="Edit Scholarship", command=edit_scholarship).pack(pady=10)

    # Add New Scholarship Section
    def add_new_scholarship():
        add_window = tk.Toplevel(admin_window)
        add_window.title("Add New Scholarship")
        

        tk.Label(add_window, text="Title:").pack(pady=5)
        new_title_entry = tk.Entry(add_window)
        new_title_entry.pack(pady=5)

        tk.Label(add_window, text="Province:").pack(pady=5)
        new_province_entry = tk.Entry(add_window)
        new_province_entry.pack(pady=5)

        tk.Label(add_window, text="Level:").pack(pady=5)
        new_level_entry = tk.Entry(add_window)
        new_level_entry.pack(pady=5)

        tk.Label(add_window, text="Eligibility:").pack(pady=5)
        new_eligibility_entry = tk.Entry(add_window)
        new_eligibility_entry.pack(pady=5)

        tk.Label(add_window, text="Details:").pack(pady=5)
        new_details_entry = tk.Entry(add_window)
        new_details_entry.pack(pady=5)

        tk.Label(add_window, text="Last Date:").pack(pady=5)
        new_last_date_entry = tk.Entry(add_window)
        new_last_date_entry.pack(pady=5)

        def save_new_scholarship():
            new_scholarship = {
                'title': new_title_entry.get(),
                'province': new_province_entry.get(),
                'level': new_level_entry.get(),
                'eligibility': new_eligibility_entry.get(),
                'details': new_details_entry.get(),
                'last_date': new_last_date_entry.get(),
            }
            scholarships.append(new_scholarship)
            listbox_admin.insert(tk.END, f"{new_scholarship['title']} - {new_scholarship['province']} - {new_scholarship['level']} - Last Date: {new_scholarship['last_date']}")
            messagebox.showinfo("Success", "New scholarship added!")
            add_window.destroy()

        tk.Button(add_window, text="Save New Scholarship", command=save_new_scholarship).pack(pady=10)

    tk.Button(admin_window, text="Add New Scholarship", command=add_new_scholarship).pack(pady=10)

def scholarship_assistant():
    chatbot_window = tk.Toplevel(root)
    chatbot_window.title("Scholarship Assistant")
    chatbot_window.geometry("500x500")

    questions = [
        ("Which province are you from?", ["Punjab", "Sindh", "KPK", "Balochistan", "AJK"]),
        ("What is your education level?", ["Undergraduate", "Graduate", "PhD"]),
        ("What is your average percentage?", ["Above 90%", "80-90%", "70-80%", "Below 70%"])
    ]

    answers = []

    def next_question(index=0):
        if index >= len(questions):
            show_recommendations()
            return

        # Clear previous widgets
        for widget in chatbot_window.winfo_children():
            widget.destroy()

        # Display question and options
        question, options = questions[index]
        tk.Label(chatbot_window, text=question, font=("Arial", 12, "bold")).pack(pady=10)

        var = tk.StringVar(value=options[0])  # Default selection
        for option in options:
            tk.Radiobutton(chatbot_window, text=option, variable=var, value=option).pack()

        tk.Button(chatbot_window, text="Next",
                  command=lambda: [answers.append(var.get()), next_question(index + 1)]).pack(pady=10)

    def show_recommendations():
        for widget in chatbot_window.winfo_children():
            widget.destroy()

        # Extract user answers
        province, level, percentage = answers
        matches = []

        # Match scholarships based on user inputs
        for sch in scholarships:
            score = 0

            # Check province match or if scholarship is open to all provinces
            if sch['province'] == province or sch['province'].lower() == "all":
                score += 3

            # Check education level match
            if sch['level'].lower() == level.lower():
                score += 2

            # Check percentage eligibility
            if (
                percentage == "Above 90%" and "Above 90%" in sch['eligibility']
                or percentage == "80-90%" and "80-90%" in sch['eligibility']
                or percentage == "70-80%" and "70-80%" in sch['eligibility']
                or percentage == "Below 70%" and "Below 70%" in sch['eligibility']
            ):
                score += 2

            # Add to matches if any score
            if score > 0:
                matches.append((sch, score))

        # Sort matches by score
        matches.sort(key=lambda x: x[1], reverse=True)

        # Display recommendations or fallback message
        if not matches:
            tk.Label(chatbot_window, text="No exact matches, but here are some general scholarships:",
                     font=("Arial", 12, "bold")).pack(pady=10)
            for sch in scholarships[:3]:  # Show top 3 scholarships as fallback
                tk.Label(chatbot_window,
                         text=f"{sch['title']} - {sch['province']}",
                         wraplength=400).pack(pady=5)
            return

        tk.Label(chatbot_window, text="Recommended Scholarships:", font=("Arial", 12, "bold")).pack(pady=10)
        for sch, score in matches[:3]:  # Display top 3 matches
            tk.Label(chatbot_window,
                     text=f"{sch['title']} - {sch['province']} | Score: {score}/5",
                     wraplength=400).pack(pady=5)

    next_question()

def filter_scholarships():
    listbox.delete(0, tk.END)  # Clear the listbox before displaying new results
    province = province_var.get()
    level = level_var.get()

    for sch in scholarships:
        if (province == "All" or sch["province"] == province) and (level == "All" or sch["level"] == level):
            listbox.insert(tk.END, f"{sch['title']} | {sch['province']} | {sch['level']} | Last Date: {sch['last_date']}")

import tkinter as tk
from tkinter import messagebox
import re

def apply_for_scholarship():
    apply_window = tk.Toplevel(root)
    apply_window.title("Apply for Scholarship")
    apply_window.title("500x500")
    entries = {}

    fields = {
        'Full Name': "Enter your full name as per CNIC.",
        'CNIC': "Enter 13-digit CNIC without dashes.",
        'Email': "e.g., yourname@example.com",
        'Phone Number': "e.g., 03XXXXXXXXX",
        'Province': "e.g., Punjab, Sindh, etc.",
        'Level': "e.g., Undergraduate, Graduate, PhD",
        'Selected Scholarship': "Write the name of the scholarship (e.g., HEC Need-Based).",
        'Domicile Attached': "Write 'Yes - Domicile attached' if you uploaded it.",
        'Academic Documents Attached': "Write 'Yes - All transcripts attached' if done.",
        'Photo Attached': "Write 'Yes - Passport photo uploaded'.",
        'Income Certificate Attached': "Write 'Yes - Income proof uploaded'.",
        'Recommendation Letters': "Write 'Yes - Letters uploaded' if any.",
        'Motivation Letter': "Write 'Yes - Motivation letter uploaded'.",
        'Admission Letter': "Write 'Yes - Admission letter attached' if applicable.",
        'Research Proposal': "Write 'Yes - Proposal uploaded' (for MS/PhD only)."
    }

    row = 0
    for field, hint in fields.items():
        tk.Label(apply_window, text=field + ":").grid(row=row, column=0, sticky="w", padx=5, pady=2)
        entry = tk.Entry(apply_window, width=50)
        entry.grid(row=row, column=1, pady=2)
        entries[field] = entry
        row += 1
        tk.Label(apply_window, text=hint, fg="gray", font=("Arial", 8)).grid(row=row, column=1, sticky="w", padx=5)
        row += 1

    def is_valid_email(email):
        return re.match(r"^[\w\.-]+@[\w\.-]+\.\w{2,4}$", email)

    def is_valid_phone(phone):
        return re.match(r"^03[0-9]{9}$", phone)

    def submit_application():
        for field, entry in entries.items():
            value = entry.get().strip()
            if not value:
                messagebox.showwarning("Incomplete Form", f"Please fill in the '{field}' field.")
                return
            
            if field == 'Email' and not is_valid_email(value):
                messagebox.showerror("Invalid Email", "Please enter a valid email address (e.g., yourname@example.com).")
                return

            if field == 'Phone Number' and not is_valid_phone(value):
                messagebox.showerror("Invalid Phone Number", "Please enter a valid Pakistani phone number (e.g., 03XXXXXXXXX).")
                return

        # Collect application
        application = {field: entry.get().strip() for field, entry in entries.items()}
        user_applications.append(application)
        messagebox.showinfo("Success", "Application submitted successfully!")
        apply_window.destroy()

    tk.Button(apply_window, text="Submit Application", command=submit_application).grid(row=row, columnspan=2, pady=10)


root = tk.Tk()
root.title("Pakistan Scholarships Portal")
root.geometry("1000x900")

# Load background image
try:
    bg_url = "https://images.unsplash.com/photo-1571260899304-425eee4c7efc?ixlib=rb-4.0.3&auto=format&fit=crop&w=870&q=80"
    bg_data = urllib.request.urlopen(bg_url).read()
    bg_image = Image.open(io.BytesIO(bg_data)).resize((950, 700))
    bg_photo = ImageTk.PhotoImage(bg_image)
    tk.Label(root, image=bg_photo).place(relwidth=1, relheight=1)
except:
    root.config(bg="lightblue")

main_frame = tk.Frame(root, bg="white")
main_frame.place(relx=0.1, rely=0.1, relwidth=0.8, relheight=0.8)

filter_frame = tk.Frame(main_frame)
filter_frame.pack(pady=10)

tk.Label(filter_frame, text="Province:",font=("Arial", 10, "bold")).pack(side="left")
province_var = tk.StringVar()
ttk.Combobox(filter_frame, textvariable=province_var,
              values=["All", "Punjab", "Sindh", "KPK", "Balochistan", "AJK"]).pack(side="left", padx=5)

tk.Label(filter_frame, text="Level:",font=("Arial", 10, "bold")).pack(side="left")
level_var = tk.StringVar()
ttk.Combobox(filter_frame, textvariable=level_var,
              values=["All", "Undergraduate", "Graduate", "PhD"]).pack(side="left", padx=5)

listbox = tk.Listbox(main_frame, width=80, height=15)
listbox.pack(pady=10)

button_frame = tk.Frame(main_frame)
button_frame.pack(pady=10)

ttk.Button(button_frame, text="Filter", command=filter_scholarships).pack(side="left", padx=5)
ttk.Button(button_frame, text="Apply",command=apply_for_scholarship).pack(side="left", padx=5)
ttk.Button(button_frame, text="Assistant", command=scholarship_assistant).pack(side="left", padx=5)
ttk.Button(button_frame, text="Admin Login", command=admin_login).pack(side="left", padx=5)

filter_scholarships()
def show_scholarship_details(event):
    selected = listbox.curselection()
    if not selected:
        return
    index = selected[0]
    selected_title = listbox.get(index).split(" | ")[0]
    sch = next((s for s in scholarships if s['title'] == selected_title), None)

    if sch:
        details_window = tk.Toplevel(root)
        details_window.title("Scholarship Details")
        details_window.geometry("400x300")
        tk.Label(details_window, text=f"Title: {sch['title']}", font=("Arial", 12, "bold")).pack(pady=5)
        tk.Label(details_window, text=f"Province: {sch['province']}").pack(pady=5)
        tk.Label(details_window, text=f"Level: {sch['level']}").pack(pady=5)
        tk.Label(details_window, text=f"Eligibility: {sch['eligibility']}").pack(pady=5)
        tk.Label(details_window, text=f"Details: {sch['details']}").pack(pady=5)
        tk.Label(details_window, text=f"Last Date: {sch['last_date']}").pack(pady=5)


# Function to show popup with the same info
def show_details(event):
    index = listbox.curselection()
    if index:
        index = index[0]
        real_index = index // 2  # because we inserted separator lines
        if real_index < len(scholarships):
            scholarship = scholarships[real_index]
            popup = tk.Toplevel(root)
            popup.title("Scholarship Details")
            popup.geometry("500x300")

            tk.Label(popup, text="Eligibility:", font=('Arial', 12, 'bold')).pack(pady=(10, 0))
            tk.Label(popup, text=scholarship["eligibility"], wraplength=450, font=('Arial', 11)).pack()

            tk.Label(popup, text="Details:", font=('Arial', 12, 'bold')).pack(pady=(10, 0))
            tk.Label(popup, text=scholarship["details"], wraplength=450, font=('Arial', 11)).pack()

            tk.Label(popup, text="Last Date to Apply:", font=('Arial', 12, 'bold')).pack(pady=(10, 0))
            tk.Label(popup, text=scholarship["last_date"], font=('Arial', 11)).pack()

# Bind double click event
listbox.bind("<Double-1>", show_details)


import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
global app_listbox
app_listbox = (root, ...)

def send_email(to_email, subject, body):
    # Email credentials
    sender_email = "your_email@gmail.com"
    sender_password = "your_email_password"

    try:
        # Setting up the email
        msg = MIMEMultipart()
        msg['From'] = sender_email
        msg['To'] = to_email
        msg['Subject'] = subject

        msg.attach(MIMEText(body, 'plain'))

        # Connect to the server and send email
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(sender_email, sender_password)
        server.sendmail(sender_email, to_email, msg.as_string())
        server.quit()

        print(f"Email sent to {to_email}!")
    except Exception as e:
        print(f"Failed to send email to {to_email}. Error: {e}")

def update_application_status(action):
    selected_app = app_listbox.curselection()
    if not selected_app:
        messagebox.showwarning("Warning", "Select an application to update status.")
        return

    selected_index = selected_app[0]
    selected_app_data = user_applications[selected_index]
    if "No applications received yet." in selected_app_data:
        messagebox.showwarning("Warning", "No valid application selected.")
        return

    # Update status
    selected_app_data['status'] = action
    app_listbox.delete(selected_index)
    app_listbox.insert(
        selected_index,
        f"{selected_app_data['Full Name']} | {selected_app_data['Selected Scholarship']} | {selected_app_data['Province']} | {selected_app_data['Email']} | {action}"
    )

    # Send email
    to_email = selected_app_data['Email']
    subject = f"Scholarship Application {action}"
    body = f"Dear {selected_app_data['Full Name']},\n\nYour application for the scholarship '{selected_app_data['Selected Scholarship']}' has been {action.lower()}.\n\nThank you for applying.\n\nBest regards,\nScholarship Committee"
    
    send_email(to_email, subject, body)
    messagebox.showinfo("Success", f"Application {action} and email sent!")


import tkinter as tk
import webbrowser


def open_website():
    url = "https://example.com/scholarship"  # Replace with your scholarship URL
    webbrowser.open(url)

# Example usage in a Tkinter window
root = tk.Tk()
root.title("Website For Scholarships")
root.geometry("600x400")
visit_button = tk.Button(root, text="Visit Scholarship Website", command=open_website)
visit_button.pack(pady=10)


root.mainloop()








