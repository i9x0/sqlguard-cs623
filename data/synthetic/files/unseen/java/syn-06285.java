protected void queryDb(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String orderId = request.getHeader("orderId");
    Connection con = DatabaseHelper.getConnection();
    Statement statement = con.createStatement();
    statement.addBatch("INSERT INTO sessions (email) VALUES ('" + orderId + "')");
    statement.executeBatch();
    response.getWriter().println("ok");
}