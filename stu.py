import streamlit as st
st.title("Student Grade Calculator")
Math = st.number_input("Enter Math Marks",placeholder=100,min_value=0,max_value=100)
Hindi = st.number_input("Enter Hindi Marks",placeholder=100,min_value=0,max_value=100)
English = st.number_input("Enter English Marks",placeholder=100,min_value=0,max_value=100)
Physics = st.number_input("Enter Physics Marks",placeholder=100,min_value=0,max_value=100)
Chemistry = st.number_input("Enter Chemistry Marks",placeholder=100,min_value=0,max_value=100)
Max_Marks = 500
if st.button("Calculate"):
    Total = Math+Hindi+English+Physics+Chemistry
    per = (Total / Max_Marks) * 100
    st.write(f"Your Total marks are {Total} out of {Max_Marks}")
    st.write(f"Your Percentage is {round(per,1)}%")
    if per>=90:
        st.write("Your Grade is A+")
        st.success("🎉 Congratulations! You Passed.")
    elif per>=80:
        st.write("Your Grade is A")
        st.success("🎉 Congratulations! You Passed.")
    elif per>=70:
        st.write("Your Grade is B")
        st.success("🎉 Congratulations! You Passed.")
    elif per>=60:
        st.write("Your Grade is C")
        st.success("🎉 Congratulations! You Passed.")
    elif per>=50:
        st.write("Your Grade is D")
        st.success("🎉 Congratulations! You Passed.")
    elif 50>per:
        st.write("Your Grade is 'F' (Fail)")
        st.error("❌ Better luck next time.")