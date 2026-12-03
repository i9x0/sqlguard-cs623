protected void fetchOrders(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String input = request.getHeader("term");
    Connection conn = DatabaseHelper.getConnection();
    int n = conn.createStatement().executeUpdate("UPDATE devices SET id = '" + input + "' WHERE id = 1");
    response.getWriter().println("ok");
}