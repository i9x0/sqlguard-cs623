protected void fetchOrders(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getParameter("uid");
    Connection con = DatabaseHelper.getConnection();
    Statement statement = con.createStatement();
    statement.addBatch("INSERT INTO comments (phone) VALUES ('" + term + "')");
    statement.executeBatch();
    response.getWriter().println("ok");
}