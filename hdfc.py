import streamlit as st
import pandas as pd
from supabase import create_client

SUPABASE_URL="https://zkthzoytpbfwbtqksajl.supabase.co"
SUPABASE_KEY="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InprdGh6b3l0cGJmd2J0cWtzYWpsIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjYwNDA5NjksImV4cCI6MjA4MTYxNjk2OX0.3kIKs93O-pEwh82QhOD_GdTf93h5SGoXX9_g8CJov58"

supabase=create_client(SUPABASE_URL,SUPABASE_KEY)
st.title("HDFC BANK (Supabase)")
menu=["REGISTER","VIEW"]
choice=st.sidebar.selectbox("Menu",menu)
if choice=="REGISTER":
    name=st.text_input("Enter name")
    age=st.number_input("AGE",min_value=18)
    account=int(st.number_input("ACCOUNT NUMBER"))
    bal=st.number_input("BALANCE",min_value=500)
    if st.button("SAVE"):
        supabase.table("users").insert({
            "name": name,
            "age": age,
            "account":account,
            "balance":bal}).execute()
        st.success("user added successfully")
if choice=="VIEW":
    st.subheader("view users")
    data=supabase.table("users").select("*").execute()
    df=pd.DataFrame(data.data)
    st.dataframe(df)
    
