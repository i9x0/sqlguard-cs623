protected void fetchOrders(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    Connection connection = dataSource.getConnection();
    ResultSet rs = connection.createStatement().executeQuery("SELECT id FROM devices WHERE city IS NOT NULL");
    response.getWriter().println("ok");
}