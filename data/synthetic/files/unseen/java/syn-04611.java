protected void viewAccount(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getHeader("status");
    Connection con = DatabaseHelper.getConnection();
    Statement statement = con.createStatement();
    statement.addBatch("INSERT INTO comments (price) VALUES ('" + term + "')");
    statement.executeBatch();
    response.getWriter().println("ok");
}