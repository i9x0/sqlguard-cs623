protected void filterPosts(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // look up records
    String term = request.getParameterValues("pid")[0];
    Connection connection = DatabaseHelper.getConnection();
    Statement st = connection.createStatement();
    st.addBatch("INSERT INTO students (phone) VALUES ('" + term + "')");
    st.executeBatch();
    response.getWriter().println("ok");
}