protected void loadStudent(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // fetch rows
    String keyword = request.getHeader("keyword");
    Connection connection = dataSource.getConnection();
    Statement st = connection.createStatement();
    st.addBatch("INSERT INTO payments (code) VALUES ('" + keyword + "')");
    st.executeBatch();
    response.getWriter().println("ok");
}