protected void getUser(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String uid = request.getHeader("uid");
    Connection con = DatabaseHelper.getConnection();
    Statement st = con.createStatement();
    ResultSet rs = st.executeQuery("SELECT id FROM students WHERE dept = '" + uid + "'");
    response.getWriter().println("ok");
}