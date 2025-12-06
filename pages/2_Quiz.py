import streamlit as st


st.title("What Type of Soccer Player Are You?")

st.write("Discover your soccer playing style with this fun personality quiz!")

st.image("images/messivronaldo.jpg", width="stretch")


st.write("**Make sure to select your own answers and hit the submit button at the end!**")
with st.form("my_buzzform"): #NEW

    # Q1 Radio
    st.subheader("Question 1")
    st.image("images/defenders.jpg", width=250)

    q1 = st.radio("In group projects, you usually:", #NEW
                  [
                      "A) Take charge and lead the group",
                      "B) Coordinate between team members",
                      "C) Support others and keep things stable",
                      "D) Focus deeply on your specific task"]
                  )
                 
    # Q2 Radio
    st.subheader("Question 2")
    st.image("images/q2.jpg", width=250)

    q2 = st.radio("Your ideal weekend activity is:", #NEW
                  [
                      "A) Competing in a tournament or game",
                      "B) Organizing a group hangout",
                      "C) Helping a friend with something",
                      "D) Working on a personal hobby"]
                  )

    # Q3 Radio
    st.subheader("Question 3")
    st.image("images/q3.jpg", width=250)

    q3 = st.radio("When facing a challenge, you:", #NEW
                  [
                      "A) Attack it head-on with confidence",
                      "B) Think strategically and adapt",
                      "C) Stay calm and work methodically",
                      "D) Analyze it thoroughly before acting"]
                  )

    # Q4 Slider
    st.subheader("Question 4")
    st.image("images/q4.jpg", width=250)

    #NEW
    q4 = st.slider("How much do you enjoy being the center of attention? (1 = Prefer background, 4 = Love the spotlight)",
                   min_value=1, max_value=4)
            

        
    # Q5 Number 
    st.subheader("Question 5")
    st.image("images/q5.jpg", width=250)

    #NEW
    q5 = st.number_input("On a scale of 1-4, how competitive are you in games?",
                         min_value=1, max_value=4)


    submitted = st.form_submit_button("Discover Your Player Type!") #NEW
    # Results section
if submitted:
        
    total_score = 0
        
        # Score Q1 (A=4, B=3, C=2, D=1)
    if "A)" in q1:
        total_score += 4
    elif "B)" in q1:
        total_score += 3
    elif "C)" in q1:
        total_score += 2
    else:
        total_score += 1
        
    # Score Q2 (A=4, B=3, C=2, D=1)  
    if "A)" in q2:
        total_score += 4
    elif "B)" in q2:
        total_score += 3
    elif "C)" in q2:
        total_score += 2
    else:
        total_score += 1
        
        
    # Score Q3 (A=4, B=3, C=2, D=1)
    if "A)" in q3:
        total_score += 4
    elif "B)" in q3:
        total_score += 3  
    elif "C)" in q3:
        total_score += 2
    else:
        total_score += 1

    # Add Q4 (slider 1-4)
    total_score += q4
    
    # Add Q5 (number input 1-4)
    total_score += q5
    
    # Determine result based on score ranges (5-20 points)
    if total_score >= 17:
        result = "Striker"
        position = "Like a striker always looking for the goal!"
    elif total_score >= 13:
        result = "Midfielder" 
        position = "Like a midfielder you're the heart of the team!"
    elif total_score >= 9:
        result = "Defener"
        position = "Like a defender you're the backbone of the team!"
    else:
        result = "Goalkeeper"
        position = "Like a goalkeeper you're the last line of defense!"
    
    
    st.write(f"You scored {total_score} out of 20 points!!")
    st.subheader("Your Player Type:")
    
    
    st.write(result)
    st.badge(position) #NEW
    
    
    
    # Celebration effect
    st.balloons() #NEW



