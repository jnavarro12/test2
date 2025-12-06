
#This File will contain the information to be displayed in your portfolio

#CHANGE BELOW
profile_picture = "images/snapshot.jpg"
about_me = """
I'm Jonathan Navarro, a first-year Computer Science student at **Georgia Tech**, originally from **San Juan, Puerto Rico**.
My interests lie in AI and startups, and I’m building a strong foundation in **web development** through hands-on projects.
Past work includes a **rainfall-prediction CNN model** built from Puerto Rico station data and this personal portfolio as my first streamlit
project.
I’m actively seeking **summer internships** where I can apply my skills and grow alongside a team and meet new people!
"""


#CHANGE BELOW (OPTIONAL)
linkedin_image_url = "https://content.linkedin.com/content/dam/me/business/en-us/amp/brand-site/v2/bg/LI-Bug.svg.original.svg"
github_image_url = "https://cdn-icons-png.flaticon.com/256/25/25231.png"
email_image_url = "https://logowik.com/content/uploads/images/513_email.jpg"

#CHANGE BELOW
my_linkedin_url = "https://www.linkedin.com/in/jonathan-navarro-7a0822286/"
my_github_url = "https://github.com/jnavarro12"
my_email_address = "jnavarro43@gatech.edu"



education_data ={
    'Degree': 'Bachelor of Science in Computer Science',
    'Institution': 'Georgia Institute of Technology',
    'Location': 'Atlanta, GA',
    'Graduation Date': 'May 2029',
    'GPA': 'N/A'
}
course_data = {
    "code":["CS 1301", "MATH 1551"], 
    "names":["Intro to CS", "Calculus 1"], 
    "semester_taken":["1st", "1st"],
    "skills":["Python, Streamlit", "Differential Calculus"],
    }
experience_data = {
    "Software Engineer at Startup": (["""- Implemented UI/UX design solutions that improved website navigation and visual consistency, contributing to enhanced user engagement and
overall platform usability."""], "images/startup.jpg"),
    "CodePath TIP 101: Technical Interview Prep in Python": (["""- Completed a 10-week course covering foundational algorithms, data structures, and problem-solving techniques essential for
                                                              technical interviews.""",
                                                              """- Developed proficiency in Python through projects involving linked lists, strings, dictionaries, two-pointer techniques,
binary search, and object-oriented programming (OOP).""",
                                                              """- Collaborated in peer-led study groups to improve coding skills and provided mutual support through mock technical interviews and
debugging sessions."""],"images/tip101.jpeg"),
    "Plant the Moon Challenge":(["""- Conducted research on lunar regolith to identify crucial nutrient availability, extraction strategies and optimal plant selection.
Applied ANOVA to compare soil groups, confirming significant differences among them.""",
                                                           """- Engineered and tested soil amendment strategies using spinach seed growth experiments during a 30 day growth period. """,
                                 """- Earned Innovation Award for extracting ferromagnetic particles from regolith, achieving strongest growth in 3:1 blend with soil."""],"images/ptmc.jpg"),
    "MIT FutureMakers Participant":(["""- Designed and programmed waste management mobile app using MIT App Inventor, enhanced with Personal Image Classifier AI to automatically differ
                                     recyclables from trash via camera input.""",
                                     """- Applied UI/UX design principles to develop an intuitive UI for community-driven waste disposal efforts, an updated map indicating disposal
locations, pick-up reminders, and preventative measures for natural disasters.""",
                                     """- Gained experience in entrepreneurship, public speaking, stakeholder analysis, and AI applications for startups."""],"images/surestart.jpg")

}

#New
experience_dates = {
    "Software Engineer at Startup": ["Aug 2025", "Present"],
    "CodePath TIP 101: Technical Interview Prep in Python": ["Jun 2025", "Aug 2025"],
    "Plant the Moon Challenge": ["Oct 2024", "May 2025"],
    "MIT FutureMakers Participant": ["Jul 2024", "Aug 2024"],

    }

projects_data = {
    """Rainfall Prediction in Puerto Rico using 1D Convolutional Neural Networks""":
    """Developed a **one-dimensional convolutional neural network** (1D-CNN)
to **predict rainfall volume** in Puerto Rico using time series data from
multiple weather stations across the island, specifically looking into
temperature, feels like index, dew point, humidity, and past
precipitation. **Preprocessed and normalized real-world meteorological
data**, designed and trained the CNN using **Python** and **TensorFlow**,
and evaluated model performance on unseen data. The project explored AI
applications in **climate resilience** and **disaster response**. Huge thanks
    to my mentor Ollantay Medina for his help through the process.""",
}

#New
projects_dates = {
    """Rainfall Prediction in Puerto Rico using 1D Convolutional Neural Networks""": ["Feb 2024", "Apr 2024"],
    
    }

#New
projects_links = {
    """Rainfall Prediction in Puerto Rico using 1D Convolutional Neural Networks""": "https://colab.research.google.com/drive/1OqO0WQBN5VN_w609pn632hTsAV-NMqma?usp=sharing"
    }

programming_data = {
    "Python": 75,
    "HTML": 65,
    "CSS": 50,
    "TypeScript": 10,
    "JavaScript": 5,
    "Java": 1
}

#CHANGE BELOW (OPTIONAL)
programming_icons = {
    "Python": "🐍",
    "HTML": "</>🌐",
    "CSS": "<>🖌️",
    "TypeScript": "🅃🅂",
    "JavaScript": "🄹🅂",
    "Java": "☕"
}
spoken_icons = {
    "English": "🇬🇧",
    "Spanish":"🇪🇸"
}

#CHANGE BELOW
spoken_data = {
    "English": "Fluent",
    "Spanish": "Fluent",
}
 
leadership_data = {
    "GT-SHPE IT Chair": ([
                         """- Improving the chapter's website, ensuring
                            information about social events and company
                            visits is accessible to 300+ members.
- Enhanced website structure by editing layout, updating links, and optimizing images
with Astro/React/Tailwind."""]
                         ,"images/shpe.jpg"),

}

#New
leadership_dates = {
    "GT-SHPE IT Chair": ["Sep 2025", "Present"]
    }
activity_data={
    "Students Organizing for Sustainability": ["- Planning to Join a current project as part of APPH1040 class."]
}

#New
activity_dates = {
    "Students Organizing for Sustainability": ["Future", "Future"]
    }


