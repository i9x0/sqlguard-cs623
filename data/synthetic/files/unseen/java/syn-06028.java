protected void findItems(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getParameterValues("category")[0];
    Connection connection = dataSource.getConnection();
    Statement stmt = connection.createStatement();
    stmt.addBatch("INSERT INTO employees (score) VALUES ('" + value + "')");
    stmt.executeBatch();
    response.getWriter().println("ok");
}