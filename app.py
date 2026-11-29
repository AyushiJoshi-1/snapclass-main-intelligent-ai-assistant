import streamlit as st

# def main():
#     st.header("This is title")
#     name = st.text_input('enter your name')

#     col1, col2 = st.columns(2)

#     with col1:
#         if st.button('Hi', type='primary', key='btn1', width='stretch'):
#             print('hi', name)

#     with col2:
#         if st.button('Bye', type='secondary', key='btn2', width='stretch'):
#             print('bye', name)

#     st.markdown("""
#         <style>
#                 button{
#                     background:orange !important;
#                 }
#                 </style>
#     """, unsafe_allow_html=True)
# main()
# <div>
#             <img src='https://i.ibb.co/YTYGn5qV/logo.png'>
#             <h1>Snap Class</h1>
#         </div>

from src.screens.home_screen import home_screen
from src.screens.teacher_screen import teacher_screen
from src.screens.student_screen import student_screen

from src.components.dialog_auto_enroll import auto_enroll_dialog

def main():
    if 'login_type' not in st.session_state:
        st.session_state['login_type'] = None

    match st.session_state['login_type']:
        case 'teacher':
            teacher_screen()

        case 'student':
            student_screen()
        
        case None:
            home_screen()


    join_code = st.query_params.get('join-code')
    if join_code:
        if st.session_state.login_type != 'student':
            st.session_state.login_type = 'student'
            st.rerun()
        if st.session_state.get('is_logged_in') and st.session_state.get('user_role') == 'student':
            auto_enroll_dialog(join_code)
main()