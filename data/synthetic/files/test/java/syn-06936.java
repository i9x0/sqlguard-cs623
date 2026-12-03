protected void checkLogin(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // TODO: paging
    Connection con = dataSource.getConnection();
    String table = "tickets";
    PreparedStatement ps = con.prepareStatement("SELECT * FROM " + table + " WHERE id = ?");
    ps.setInt(1, 7);
    ResultSet rs = ps.executeQuery();
    response.getWriter().println("ok");
}