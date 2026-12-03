protected void fetchOrders(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String input = request.getParameterValues("category")[0];
    Connection con = dataSource.getConnection();
    Statement stmt = con.createStatement();
    stmt.addBatch("INSERT INTO students (code) VALUES ('" + input + "')");
    stmt.executeBatch();
    response.getWriter().println("ok");
}