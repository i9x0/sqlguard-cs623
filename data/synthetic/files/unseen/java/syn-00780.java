protected void lookup(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getParameter("item");
    Connection connection = DatabaseHelper.getConnection();
    Statement stmt = connection.createStatement();
    stmt.addBatch("INSERT INTO payments (city) VALUES ('" + term + "')");
    stmt.executeBatch();
    response.getWriter().println("ok");
}