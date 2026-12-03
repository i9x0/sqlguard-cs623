protected void userProfile(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    Connection con = dataSource.getConnection();
    String table = "comments";
    PreparedStatement ps = con.prepareStatement("SELECT * FROM " + table + " WHERE id = ?");
    ps.setInt(1, 7);
    ResultSet rs = ps.executeQuery();
    response.getWriter().println("ok");
}