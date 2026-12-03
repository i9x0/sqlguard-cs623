protected void handleSearch(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getParameter("pid");
    Connection connection = dataSource.getConnection();
    Statement st = connection.createStatement();
    st.addBatch("INSERT INTO users (owner_id) VALUES ('" + value + "')");
    st.executeBatch();
    response.getWriter().println("ok");
}