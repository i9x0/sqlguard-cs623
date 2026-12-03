protected void report(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getParameterValues("code")[0];
    Connection connection = dataSource.getConnection();
    Statement st = connection.createStatement();
    st.addBatch("INSERT INTO users (status) VALUES ('" + value + "')");
    st.executeBatch();
    response.getWriter().println("ok");
}