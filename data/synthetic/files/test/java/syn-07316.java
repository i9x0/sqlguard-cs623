protected void getUser(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getParameterValues("q")[0];
    Connection conn = dataSource.getConnection();
    String stmtText = "SELECT * FROM employees WHERE owner_id = '" + term + "'";
    Statement st = conn.createStatement();
    ResultSet rs = st.executeQuery(stmtText);
    response.getWriter().println("ok");
}