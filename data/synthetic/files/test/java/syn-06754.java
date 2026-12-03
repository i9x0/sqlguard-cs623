protected void fetchOrders(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String name = request.getParameter("name");
    Connection connection = DatabaseHelper.getConnection();
    int n = connection.createStatement().executeUpdate("UPDATE payments SET dept = '" + name + "' WHERE id = 1");
    response.getWriter().println("ok");
}