import streamlit as st
from PIL import Image
from index import process
st.title("Image caption generator!")
st.subheader("Upload your image to get the desc!")

a=st.file_uploader("Upload your Image!")
if a is not None:
    out=process(a)
    if len(out)==0:
      st.error("something went wrong!")
    else:
       st.image(a)
       st.success(out)
else:
   st.warning("Upload a Image!!!!")





