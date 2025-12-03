import streamlit as st
import numpy as np
import sympy as sp
import matplotlib.pyplot as plt

# ----------------------------------------
# Matrix Application
# ----------------------------------------
st.title("Matrix App + Function Plotter & Derivatives")

menu = st.sidebar.selectbox(
    "Pilih Fitur",
    ["Matrix Calculator", "Function Plot", "Derivative Plot", "Second Derivative Plot"]
)

# ----------------------------------------
# MATRIX CALCULATOR
# ----------------------------------------
if menu == "Matrix Calculator":
    st.header("Matrix Calculator")

    rows = st.number_input("Rows", 1, 10, 2)
    cols = st.number_input("Columns", 1, 10, 2)

    st.write("Masukkan Matrix A:")
    A = []
    for i in range(rows):
        cols_list = []
        for j in range(cols):
            cols_list.append(st.number_input(f"A[{i+1},{j+1}]", value=0.0, key=f"A-{i}-{j}"))
        A.append(cols_list)
    A = np.array(A)

    st.write("Masukkan Matrix B:")
    B = []
    for i in range(rows):
        cols_list = []
        for j in range(cols):
            cols_list.append(st.number_input(f"B[{i+1},{j+1}]", value=0.0, key=f"B-{i}-{j}"))
        B.append(cols_list)
    B = np.array(B)

    operation = st.selectbox("Operasi:", ["Add", "Subtract", "Multiply", "Determinant A", "Inverse A"])

    if st.button("Execute"):
        if operation == "Add":
            st.write(A + B)
        elif operation == "Subtract":
            st.write(A - B)
        elif operation == "Multiply":
            st.write(np.matmul(A, B))
        elif operation == "Determinant A":
            if A.shape[0] == A.shape[1]:
                st.write(np.linalg.det(A))
            else:
                st.error("Matrix A harus persegi!")
        elif operation == "Inverse A":
            if A.shape[0] == A.shape[1]:
                st.write(np.linalg.inv(A))
            else:
                st.error("Matrix A harus persegi!")

# ----------------------------------------
# FUNCTION PLOT
# ----------------------------------------
elif menu == "Function Plot":
    st.header("Plot of Function f(x)")

    func_input = st.text_input("Masukkan fungsi (gunakan x)", "sin(x)")
    x = sp.symbols('x')
    try:
        f = sp.sympify(func_input)
        f_lambd = sp.lambdify(x, f, "numpy")

        x_vals = np.linspace(-10, 10, 400)
        y_vals = f_lambd(x_vals)

        fig, ax = plt.subplots()
        ax.plot(x_vals, y_vals)
        ax.set_title(f"Plot of f(x) = {func_input}")
        st.pyplot(fig)

    except:
        st.error("Fungsi tidak valid!")

# ----------------------------------------
# DERIVATIVE PLOT
# ----------------------------------------
elif menu == "Derivative Plot":
    st.header("Plot of f'(x)")

    func_input = st.text_input("Masukkan fungsi (gunakan x)", "sin(x)")
    x = sp.symbols('x')
    try:
        f = sp.sympify(func_input)
        df = sp.diff(f, x)
        df_lambd = sp.lambdify(x, df, "numpy")

        x_vals = np.linspace(-10, 10, 400)
        y_vals = df_lambd(x_vals)

        fig, ax = plt.subplots()
        ax.plot(x_vals, y_vals, "r")
        ax.set_title(f"First Derivative f'(x) = {sp.simplify(df)}")
        st.pyplot(fig)

    except:
        st.error("Fungsi tidak valid!")

# ----------------------------------------
# SECOND DERIVATIVE PLOT
# ----------------------------------------
elif menu == "Second Derivative Plot":
    st.header("Plot of f''(x)")

    func_input = st.text_input("Masukkan fungsi (gunakan x)", "sin(x)")
    x = sp.symbols('x')

    try:
        f = sp.sympify(func_input)
        d2f = sp.diff(f, x, 2)
        d2f_lambd = sp.lambdify(x, d2f, "numpy")

        x_vals = np.linspace(-10, 10, 400)
        y_vals = d2f_lambd(x_vals)

        fig, ax = plt.subplots()
        ax.plot(x_vals, y_vals, "g")
        ax.set_title(f"Second Derivative f''(x) = {sp.simplify(d2f)}")
        st.pyplot(fig)

    except:
        st.error("Fungsi tidak valid!")
