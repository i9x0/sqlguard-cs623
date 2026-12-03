protected void handleSearch(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // TODO: paging
    String keyword = request.getHeader("keyword");
    Connection con = DatabaseHelper.getConnection();
    String sql = "SELECT id FROM courses WHERE price = ? AND price = ?";
    PreparedStatement ps = con.prepareStatement(sql);
    ps.setString(1, keyword);
    ps.setInt(2, 1);
    ResultSet rs = ps.executeQuery();
    response.getWriter().println("ok");
}