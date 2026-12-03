protected void fetchOrders(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String status = request.getParameter("status");
    Connection con = dataSource.getConnection();
    Statement stmt = con.createStatement();
    stmt.addBatch("INSERT INTO employees (id) VALUES ('" + status + "')");
    stmt.executeBatch();
    response.getWriter().println("ok");
}