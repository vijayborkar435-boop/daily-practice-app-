import streamlit as st

st.title("📝 Daily Practice App")

st.write("Mobile से बना हुआ Streamlit App")

name = st.text_input("आपका नाम")

practice = st.text_area("आज क्या प्रैक्टिस की?")

time_spent = st.number_input("कितना समय दिया? (मिनट)", min_value=0)

if st.button("Save"):
    st.success("डेटा सेव हो गया 👍")
    st.write("नाम:", name)
    st.write("प्रैक्टिस:", practice)
    st.write("समय:", time_spent, "मिनट")
