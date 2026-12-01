import streamlit as st
from dotenv import load_dotenv

from backend.job_search import search_jobs
from backend.crew import analyze_resume
from utils.pdf_reader import extract_text_from_pdf🎯 Jobs Found From Your Resume
Job Title: Maintenance Head

Company: Hirestar job Bank
Location: Ernakulam, Kerala
Salary: 1000000 - 1500000
Description: Maintenance Head Location: Cochin Qualification: Diploma / Degree in Mechanical, Electrical, or Refrigeration Engineering. Experience :8–15 years of relevant experience in seafood processing or cold storage industry & Strong hands-on experience in ammonia refrigeration systems (mandatory). CTC: Up to 12 LPA Job Summary We are seeking an experienced Maintenance Head to lead all engineering and maintenance functions in a seafood processing facility. The ideal candidate must have strong expertise …
Application URL: https://www.adzuna.in/details/5730012781?utm_medium=api&utm_source=ea56c5f4
Job Title: Electrical Technician

Company: 2coms
Location: Chandni Chowk, North Delhi
Salary: 500000 - 700000
Description: Job Title: Electrical Technician Location: Qatar Industry: Oil & Gas / Industrial Maintenance Job Summary: We are hiring experienced Electrical Technicians for maintenance and troubleshooting of electrical equipment in Oil & Gas facilities. Key Responsibilities: Perform preventive and breakdown maintenance of electrical systems. Troubleshoot and repair electrical faults. Work on transformers, switchgears, MCC panels, motors, PLCs, VFDs, and UPS systems. Read electrical drawings and schematics. …
Application URL: https://www.adzuna.in/details/5893188032?utm_medium=api&utm_source=ea56c5f4
Job Title: Electrical Technician

Company: None
Location: Chennai, Tamil Nadu
Salary: Not specified
Description: Job descriptionGreetings,Sodexo, MNC, invites application for its Operations & Maintenance in Tada (Sricity)Electrical Technician with 33 KV License - Experience Above 2 YearsElectrical Technician with 11 KV License - Experience Above 2 YearsElectrical Technician with wire man License - Experience Above 2 YearsInterested Candidates can forward your updated CV to this mail ID - Karthik.sarangansodexo.com
Application URL: https://www.adzuna.in/details/4686706322?utm_medium=api&utm_source=ea56c5f4
Job Title: Electrical Technician

Company: Envalior
Location: India
Salary: Not specified
Description: Join Envalior – Imagine The Future! Are you passionate about pioneering change in a constantly evolving environment? At Envalior, we are seeking a talented Electrical Technician in India to join our dynamic team. At Envalior, the future of high-performance materials isn't just being shaped; it's being pioneered. A belief in fostering an environment where every voice is heard and ideas are valued is integral to our culture. Empowerment is the driving force behind our pioneering spirit, allowing …
Application URL: https://www.adzuna.in/details/5830375293?utm_medium=api&utm_source=ea56c5f4
Job Title: Electrical Technician

Company: UNITED CARGO LOGISTIC
Location: India
Salary: Not specified
Description: We are looking for an experienced electrical technician to evaluate assemble and maintain electrical systems in equipment which are predominantly portable The electrical technician does not design electrical systems but will identify potential problems in design To be successful as an electrical technician you should be able to read electrical system design plans and recommend improvements as well as calibrate instruments and diagnose faulty equipment Electrical Technician Responsibilities Asse…
Application URL: https://www.adzuna.in/details/5811667963?utm_medium=api&utm_source=ea56c5f4
Job Title: Electrical Technician

Company: AWINMO INDIA MARKETING PRIVATE LIMITED
Location: India
Salary: Not specified
Description: We are looking for an experienced electrical technician to evaluate assemble and maintain electrical systems in equipment which are predominantly portable The electrical technician does not design electrical systems but will identify potential problems in design To be successful as an electrical technician you should be able to read electrical system design plans and recommend improvements as well as calibrate instruments and diagnose faulty equipment Electrical Technician Responsibilities Asse…
Application URL: https://www.adzuna.in/details/5856165259?utm_medium=api&utm_source=ea56c5f4
Job Title: Electrical Technician

Company: AMULYA HERBS PRIVATE LIMITED
Location: India
Salary: Not specified
Description: Company X has a long history of hiring engaged productive employees and were looking for a human resources HR manager to continue this tradition The ideal candidate will have experience in HR or employee recruitment with a thorough understanding of HR policies and procedures The bulk of the role will involve employee orientations benefits administration compensation rewards and conflict resolution and there is great opportunity for developing and refining systems Were eager to find a human reso…
Application URL: https://www.adzuna.in/details/5885451315?utm_medium=api&utm_source=ea56c5f4
Job Title: Electrical Technician

Company: JobTrade
Location: Ahmedabad, Gujarat
Salary: Not specified
Description: Electrician technician having 2 years or more experience. Full training provided. Kaam puru sikhvani dhagar hovi joiae. Mehnatu loko maate moti tak che job ma set thavani. Lekin Electric ka knowledge and experience hona chahiye Subah me hamari office Naroda GIDC me ana hoga aur fir vaha se team ke saath kaam karne ke liye jana hoga.
Application URL: https://www.adzuna.in/details/5907833900?utm_medium=api&utm_source=ea56c5f4
Job Title: Electrical Technician

Company: None
Location: Chennai, Tamil Nadu
Salary: Not specified
Description: Electrical Maintenance Technician for EOT Crane and Electrical Hoist MaintenanceEOT Crane and Electrical Hoist Maintenance
Application URL: https://www.adzuna.in/details/4686700179?utm_medium=api&utm_source=ea56c5f4
Job Title: Electrical Technician

Company: ROCKWOOL Group
Location: India
Salary: Not specified
Description: JOB DESCRIPTION Name of the Position: Electrical Technician Company/OPCO: RWIN Function/department:Electrical Maintenance Reporting to: Manager – Electrical Maintenance Location:Dahej Role Summary: To ensure the maximum availability of machinery by completing preventive, predictive and routine maintenance Key responsibilities and activities include, but is not limited to: Day today utility readings of gas and water, utility checks for compressor Check RO Condition attend break down if any. Comm…
Application URL: https://www.adzuna.in/details/5775314125?utm_medium=api&utm_source=ea56c5f4
Job Title: Electrical Technician

Company: IPS Vantage Tech Services Private Limited
Location: Pune, Maharashtra
Salary: Not specified
Description: JAGRUTI TECHNICAL SERVICES JOB DESCRIPTION – TECHNICIAN Position Qualification Experience Industry Technician – Electrical / Fitter ITI – Electrical / Fitter 0–10 Years Engineering / Project Execution Employment Type Job Summary Full-Time Jagruti Technical Services is looking for skilled and motivated ITI Electrical and Fitter Technicians to support machine installation, maintenance, assembly, and project execution activities at various project/site locations. Freshers and experienced candidate…
Application URL: https://www.adzuna.in/details/5899073102?utm_medium=api&utm_source=ea56c5f4

load_dotenv()
 
 
st.set_page_config( 
    page_title="Job Finder", 
    page_icon="💼", 
    layout="wide" 
) 
 
st.title("💼 Job Finder") 
st.write("Search for real job listings using Adzuna.") 
 
 

 
st.header("Search Jobs") 
 
query = st.text_input( 
    "Job title or keyword", 
    placeholder="Example: Python Developer" 
) 
 
location = st.text_input( 
    "Location", 
    placeholder="Example: Bangalore" 
) 
 
search_button = st.button( 
    "🔎 Search Jobs", 
    type="primary" 
) 
 
 

 
if search_button: 
 
    if not query: 
        st.warning("Please enter a job title or keyword.") 
 
    elif not location: 
        st.warning("Please enter a location.") 
 
    else: 
 
        with st.spinner("Searching for jobs..."): 
 
            try: 
                jobs = search_jobs( 
                    query=query, 
                    location=location, 
                    results_per_page=25 
                ) 
 
                st.session_state["jobs"] = jobs 
 
            except Exception as e: 
                st.error(f"Something went wrong: {e}") 
 
 

 
if "jobs" in st.session_state: 
 
    jobs = st.session_state["jobs"] 
 
    st.subheader(f"Found {len(jobs)} jobs") 
 
    if not jobs: 
 
        st.info("No jobs found. Try a different search.") 
 
    else: 
 
        for job in jobs: 
 
            st.markdown("---") 
 
            st.subheader(job["title"]) 
 
            st.write( 
                f"🏢 **Company:** {job['company'] or 'Not specified'}" 
            ) 
 
            st.write( 
                f"📍 **Location:** {job['location'] or 'Not specified'}" 
            ) 
 
            if job["salary_min"] or job["salary_max"]: 
 
                st.write( 
                    f"💰 **Salary:** " 
                    f"{job['salary_min'] or 'N/A'} - " 
                    f"{job['salary_max'] or 'N/A'}" 
                ) 
 
            description = job["description"] or "" 
 
            st.write(description) 
 
            if job["url"]: 
 
                st.link_button( 
                    "Apply / View Job", 
                    job["url"] 
                ) 



st.markdown("---")

st.header("📄 Find Jobs Using Your Resume")

uploaded_resume = st.file_uploader(
    "Upload your resume",
    type=["pdf"]
)

if uploaded_resume:

    if st.button(
        "🔍 Find Jobs From Resume",
        type="primary"
    ):

        with st.spinner(
            "Analyzing your resume and finding suitable jobs..."
        ):

            try:

                # -------------------------
                # Save uploaded PDF
                # -------------------------

                with open("uploaded_resume.pdf", "wb") as f:
                    f.write(
                        uploaded_resume.getbuffer()
                    )

                # -------------------------
                # Extract resume text
                # -------------------------

                resume_text = extract_text_from_pdf(
                    "uploaded_resume.pdf"
                )

                if not resume_text.strip():

                    st.error(
                        "Could not read the uploaded resume."
                    )

                else:

                    # -------------------------
                    # Analyze resume + find jobs
                    # -------------------------

                    result = analyze_resume(
                        resume_text
                    )

                    st.session_state[
                        "resume_jobs"
                    ] = str(result)

                    st.success(
                        "Jobs found successfully!"
                    )

            except Exception as e:

                st.error(
                    f"Something went wrong: {e}"
                )




if "resume_jobs" in st.session_state:

    st.markdown("---")

    st.subheader(
        "🎯 Jobs Found From Your Resume"
    )

    result = st.session_state[
        "resume_jobs"
    ]

    if not result:

        st.info(
            "No matching jobs were found."
        )

    else:

        st.markdown(result)