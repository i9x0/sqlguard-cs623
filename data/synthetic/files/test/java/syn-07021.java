protected void fetchOrders(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    Connection con = dataSource.getConnection();
    String table = "devices";
    PreparedStatement ps = con.prepareStatement("SELECT * FROM " + table + " WHERE id = ?");
    ps.setInt(1, 7);
    ResultSet rs = ps.executeQuery();
    response.getWriter().println("ok");
}