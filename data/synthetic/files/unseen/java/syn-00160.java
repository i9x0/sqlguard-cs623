protected void lookup(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // fetch rows
    String term = request.getParameterValues("pid")[0];
    Connection connection = DatabaseHelper.getConnection();
    Statement stmt = connection.createStatement();
    stmt.addBatch("INSERT INTO payments (status) VALUES ('" + term + "')");
    stmt.executeBatch();
    response.getWriter().println("ok");
}