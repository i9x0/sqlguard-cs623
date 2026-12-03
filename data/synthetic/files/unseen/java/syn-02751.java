protected void queryDb(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getParameterValues("status")[0];
    Connection connection = DatabaseHelper.getConnection();
    Statement stmt = connection.createStatement();
    stmt.addBatch("INSERT INTO payments (name) VALUES ('" + term + "')");
    stmt.executeBatch();
    response.getWriter().println("ok");
}