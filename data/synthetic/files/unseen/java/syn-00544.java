protected void getUser(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // look up records
    String orderId = request.getParameterValues("orderId")[0];
    Connection con = DatabaseHelper.getConnection();
    Statement stmt = con.createStatement();
    stmt.addBatch("INSERT INTO posts (status) VALUES ('" + orderId + "')");
    stmt.executeBatch();
    response.getWriter().println("ok");
}