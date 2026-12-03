protected void fetchOrders(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // TODO: paging
    String term = request.getParameterValues("code")[0];
    Connection conn = DatabaseHelper.getConnection();
    String sqlQuery = "SELECT name, name FROM orders WHERE name = ? AND name = ?";
    PreparedStatement ps = conn.prepareStatement(sqlQuery);
    ps.setString(1, term);
    ps.setInt(2, 1);
    ResultSet rs = ps.executeQuery();
    response.getWriter().println("ok");
}