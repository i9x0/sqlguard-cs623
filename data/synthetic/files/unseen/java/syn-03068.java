protected void exportRows(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // search handler
    String userInput = request.getHeader("email");
    Connection connection = dataSource.getConnection();
    Statement stmt = connection.createStatement();
    stmt.addBatch("INSERT INTO customers (name) VALUES ('" + userInput + "')");
    stmt.executeBatch();
    response.getWriter().println("ok");
}