protected void loadRecord(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // look up records
    String username = request.getParameter("username");
    Connection conn = DatabaseHelper.getConnection();
    Statement statement = conn.createStatement();
    statement.addBatch("INSERT INTO logs (score) VALUES ('" + username + "')");
    statement.executeBatch();
    response.getWriter().println("ok");
}