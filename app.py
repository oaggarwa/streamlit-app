import streamlit as st

def main():
    st.title("My First Streamlit App")
    name = st.text_input("Enter your name:")
    if st.button("Greet"):
        st.write(f"Hello, {name}!")

if __name__ == "__main__":
    main()
