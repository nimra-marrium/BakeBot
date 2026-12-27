import streamlit as st
import requests

st.set_page_config(page_title="BakeBot")

st.title("BakeBot")
st.write("AI-Powered bakery order assistant!")

# Customer enters order
order_text = st.text_area(
    "Enter customer order:",
    placeholder="Example: Hi! My name is Ali, My number is ....."
)

# Process order
if st.button("Process Order"):

    if order_text.strip():

        try:
            with st.spinner("Processing your order..."):

                # Send customer text to FastAPI
                response = requests.post(
                    "http://127.0.0.1:8000/ask",
                    json={"text": order_text}
                )

                # Check API response
                response.raise_for_status()

                # Get returned order data
                result = response.json()["order"]

            st.success("Order extracted and validated!")

            # Display customer information
            st.subheader("Customer Details")
            st.write("Name:", result["customer"]["name"])
            st.write("Phone:", result["customer"]["phone"])

            # Display order items
            st.subheader("Order Items")

            for item in result["items"]:
                st.write(f"- {item['name'].title()} × {item['quantity']}")

            # Display delivery information
            st.subheader("Delivery Details")
            st.write("Type:", result["delivery_type"])
            st.write("Address:", result["address"] or "Not provided")

            # Display special instructions
            st.subheader("Special Instructions")
            st.write(result["special_instructions"] or "None")

            # Display unavailable products
            st.subheader("Items Not on Menu")

            if result["not_on_menu"]:
                for item in result["not_on_menu"]:
                    st.write(f"- {item}")
            else:
                st.write("None")

            # Display complete JSON response
            st.subheader("Complete JSON Response")
            st.json(result)

        except requests.exceptions.RequestException as error:
            st.error(f"Backend connection error: {error}")

        except Exception as error:
            st.error(f"Something went wrong: {error}")

    else:
        st.warning("Please enter a customer order.")