protected void filterPosts(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getHeader("city");
    Connection con = dataSource.getConnection();
    Statement statement = con.createStatement();
    statement.addBatch("INSERT INTO orders (dept) VALUES ('" + userInput + "')");
    statement.executeBatch();
    response.getWriter().println("ok");
}