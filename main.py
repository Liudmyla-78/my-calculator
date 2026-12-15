print("=====Мій калькулятор=====")
      import streamlit as st

st.title("Yup! I have an app")

a = st.number_input("Введіть перше число:", value=0.0)
b = st.number_input("Введіть друге число:", value=0.0)

d = st.selectbox("Оберіть дію:", ["1. Додавання (+)", "2. Віднімання (-)", "3. Множення (*)", "4. Ділення (/)"])

if st.button("Порахувати"):
    if d.startswith("1"):
        st.success(f"Результат: {a + b}")
    elif d.startswith("2"):
    st.success(f"Результат: {a - b}")
    elif d.startswith("3"):
        st.success(f"Результат: {a * b}")
    elif d.startswith("4"):
        if b != 0:
            st.success(f"Результат: {a / b}")
        else:
            st.error("Помилка! На нуль ділити не можна.")
