# -*- coding: utf-8 -*-
"""
Created on Tue Dec  9 21:12:28 2025

@author: xm7303
"""

import streamlit as st

st.set_page_config(
    page_title="Linear Transformation Playground",
    layout="wide"
)

st.title("Linear Transformation Playground")

st.write(
    """
    Choose a visualization mode:

    - **2D Transform**: random points in the plane, 2×2 matrix, eigenvectors, SVD cartoon.
    - **3D Transform**: random points + cube in 3D, 3×3 matrix, eigenvectors, 3D SVD path + MP4.
    """
)

col1, col2 = st.columns(2)

with col1:
    st.subheader("2D Transform")
    st.write(
        """
        Explore how a 2×2 matrix stretches, shears, and rotates a cloud of points
        in the plane, and how its eigenvectors and SVD explain the motion.
        """
    )
    if st.button("Go to 2D Transform"):
        # Needs Streamlit's multipage + switch_page
        st.switch_page("pages/1_2D_Transform.py")

with col2:
    st.subheader("3D Transform")
    st.write(
        """
        See a 3×3 matrix transform a 3D point cloud and cube, with eigenvectors in 3D
        and a rotation–stretch–rotation SVD path (plus an MP4 animation).
        """
    )
    if st.button("Go to 3D Transform"):
        st.switch_page("pages/2_3D_Transform.py")
