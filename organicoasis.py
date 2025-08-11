import streamlit as st

# Website Title
st.title("Organic Oasis🥗")

# Sidebar navigation
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Home", "Menu", "Contact"])

# Home Page
if page == "Home":
    st.header("Welcome to Organic Oasis")
    st.write("Your favorite food, made organically and fresh.")
    

# Menu Page
elif page == "Menu":
    st.header("Our Menu")
    menu_items = [
        {
            "Name": "Mango Pickle",
            "Quantity":"200 gm",
            "Price": "₹ 125",
            "Description": "Desi Mango Delight,Made With Love And Care",
        },
        {
            "name": "Veggie Burger",
            "price": "$8",
            "description": "Grilled veggie patty with lettuce, tomato, and aioli.",
        },
        {
            "name": "Caesar Salad",
            "price": "$7",
            "description": "Crisp romaine, parmesan, croutons, and Caesar dressing.",
        },
    ]
    for item in menu_items:
        st.subheader(f"{item['Name']} - {item['Price']}")
        st.write(item["Description"])

# Contact Page
elif page == "Contact":
    st.header("Contact Us")
    st.write("📞 Phone: +91 9307946976")
    st.write("📧 Email:organicoasis127@gmail.com")
    with st.form("contact_form"):
        name = st.text_input("Your Name")
        email = st.text_input("Your Email")
        message = st.text_area("Your Message")
        submitted = st.form_submit_button("Send")
        if submitted:
            st.success("Thank you for contacting us! We'll get back to you soon.")
