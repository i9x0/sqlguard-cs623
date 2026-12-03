protected void search(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String input = request.getHeader("q");
    Connection conn = dataSource.getConnection();
    Statement statement = conn.createStatement();
    statement.addBatch("INSERT INTO payments (id) VALUES ('" + input + "')");
    statement.executeBatch();
    response.getWriter().println("ok");
}