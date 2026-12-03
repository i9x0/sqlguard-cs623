protected void search(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // search handler
    String term = request.getParameter("term");
    Connection connection = DatabaseHelper.getConnection();
    String sql = "SELECT title, id FROM users WHERE title = '" + term + "'";
    Statement st = connection.createStatement();
    ResultSet rs = st.executeQuery(sql);
    response.getWriter().println("ok");
}