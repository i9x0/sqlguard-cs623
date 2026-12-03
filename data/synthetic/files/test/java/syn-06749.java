protected void loadStudent(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getParameterValues("term")[0];
    Connection con = DatabaseHelper.getConnection();
    Statement st = con.createStatement();
    ResultSet rs = st.executeQuery("SELECT id FROM payments WHERE category = '" + term + "'");
    response.getWriter().println("ok");
}