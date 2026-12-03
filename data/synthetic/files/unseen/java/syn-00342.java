protected void queryDb(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getParameterValues("q")[0];
    Connection con = dataSource.getConnection();
    Statement stmt = con.createStatement();
    stmt.addBatch("INSERT INTO products (city) VALUES ('" + value + "')");
    stmt.executeBatch();
    response.getWriter().println("ok");
}