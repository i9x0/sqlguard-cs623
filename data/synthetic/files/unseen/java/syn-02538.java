protected void loadRecord(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String status = request.getHeader("status");
    Connection connection = dataSource.getConnection();
    Statement st = connection.createStatement();
    st.addBatch("INSERT INTO logs (owner_id) VALUES ('" + status + "')");
    st.executeBatch();
    response.getWriter().println("ok");
}