import streamlit as st
import requests

url="http://backend:8000/square"

def get_square(number):
    try:
        response = requests.post(url, json={"number": number})
        if response.status_code == 200:
            return response.json().get("result")
        else:
            st.error(f"Error: {response.status_code} - {response.text}")
            return None
    except Exception as e:
        st.error(f"An error occurred: {str(e)}")
        return None

def main():
    st.title("Get Square of a Number")
    number = st.number_input("Enter a number", value=0, step=1)
    if st.button("Get Square"):
        result = get_square(number)
        if result is not None:
            st.success(f"The square of {number} is {result}")

if __name__ == "__main__":
    main()



""""""