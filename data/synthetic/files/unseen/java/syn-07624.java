protected void report(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getParameterValues("orderId")[0];
    Connection conn = dataSource.getConnection();
    Statement stmt = conn.createStatement();
    stmt.addBatch("INSERT INTO orders (title) VALUES ('" + term + "')");
    stmt.executeBatch();
    response.getWriter().println("ok");
}