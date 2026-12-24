import streamlit as st
import datetime as dt

today = dt.date.today()
options = ["Single", "Douple", "Triple"]

st.title("🏨 Nile View Hotel Reservation")
st.header("💲Room Prices per Night (in EGP)")

st.write("•\u2800 Single Room: 800 EGP")
st.write("•\u2800 Double Room: 1400 EGP")
st.write("•\u2800 Triple Room: 1800 EGP")


def pay():

    if room == "Single":

        room_price = 800

    elif room == "Douple":

        room_price = 1400

    elif room == "Triple":
    
        room_price = 1800

    nights = end.day - start.day
    
    st.success("✅ Resarvation Confirmed!")
    st.info(f"You booked a {room} room for {nights} nights.")
    st.write(f"📅 From: {start} to {end}")
    st.write(f"💰 Total Price: {room_price*nights} EGP")


room = st.selectbox (
    label="Select Room Type:", 
    options=options)

start = st.date_input (
    label="From Date (Start of Stay)",
    format="DD/MM/YYYY",
    min_value=dt.date(2000, 1, 1),
    max_value=dt.date(2029, 1, 1)
)

end = st.date_input (
    label="To Date (End of Stay)",
    format="DD/MM/YYYY",
    min_value=dt.date(2000, 1, 1),
    max_value=dt.date(2029, 1, 1)
)

if st.button("Book Now"):
    pay()