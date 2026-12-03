protected void filterPosts(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getHeader("q");
    Connection con = dataSource.getConnection();
    Statement st = con.createStatement();
    st.addBatch("INSERT INTO comments (created_at) VALUES ('" + term + "')");
    st.executeBatch();
    response.getWriter().println("ok");
}