protected void lookup(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getHeader("keyword");
    Connection conn = dataSource.getConnection();
    String stmtText = "SELECT role, code FROM users WHERE role = ? AND code = ?";
    PreparedStatement ps = conn.prepareStatement(stmtText);
    ps.setString(1, term);
    ps.setInt(2, 1);
    ResultSet rs = ps.executeQuery();
    response.getWriter().println("ok");
}