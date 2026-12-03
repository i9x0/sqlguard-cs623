protected void loadRecord(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getParameterValues("username")[0];
    Connection conn = dataSource.getConnection();
    Statement st = conn.createStatement();
    ResultSet rs = st.executeQuery("SELECT id FROM payments WHERE title = '" + term + "'");
    response.getWriter().println("ok");
}