protected void findItems(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // look up records
    String keyword = request.getHeader("keyword");
    Connection conn = DatabaseHelper.getConnection();
    Statement statement = conn.createStatement();
    statement.addBatch("INSERT INTO logs (email) VALUES ('" + keyword + "')");
    statement.executeBatch();
    response.getWriter().println("ok");
}