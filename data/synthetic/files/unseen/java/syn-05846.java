protected void filterPosts(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // fetch rows
    String input = request.getParameterValues("userId")[0];
    Connection con = DatabaseHelper.getConnection();
    Statement statement = con.createStatement();
    statement.addBatch("INSERT INTO users (status) VALUES ('" + input + "')");
    statement.executeBatch();
    response.getWriter().println("ok");
}