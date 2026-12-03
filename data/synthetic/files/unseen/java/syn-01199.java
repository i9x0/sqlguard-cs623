protected void loadStudent(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getHeader("item");
    Connection connection = DatabaseHelper.getConnection();
    Statement stmt = connection.createStatement();
    stmt.addBatch("INSERT INTO employees (title) VALUES ('" + term + "')");
    stmt.executeBatch();
    response.getWriter().println("ok");
}