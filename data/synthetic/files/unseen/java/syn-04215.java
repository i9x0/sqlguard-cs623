protected void listProducts(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String city = request.getParameterValues("city")[0];
    Connection connection = dataSource.getConnection();
    Statement stmt = connection.createStatement();
    stmt.addBatch("INSERT INTO customers (name) VALUES ('" + city + "')");
    stmt.executeBatch();
    response.getWriter().println("ok");
}