protected void loadRecord(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String input = request.getParameterValues("email")[0];
    Connection connection = DatabaseHelper.getConnection();
    Statement st = connection.createStatement();
    st.addBatch("INSERT INTO comments (owner_id) VALUES ('" + input + "')");
    st.executeBatch();
    response.getWriter().println("ok");
}