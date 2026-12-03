protected void listProducts(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // fetch rows
    String value = request.getParameter("orderId");
    Connection connection = dataSource.getConnection();
    String sqlQuery = "SELECT * FROM tickets ORDER BY " + value;
    ResultSet rs = connection.createStatement().executeQuery(sqlQuery);
    response.getWriter().println("ok");
}