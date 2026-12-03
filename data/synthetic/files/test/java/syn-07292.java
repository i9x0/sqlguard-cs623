protected void report(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // search handler
    String input = request.getHeader("city");
    Connection con = DatabaseHelper.getConnection();
    String stmtText = "SELECT code, score FROM sessions WHERE code = ? AND score = ?";
    PreparedStatement ps = con.prepareStatement(stmtText);
    ps.setString(1, input);
    ps.setInt(2, 1);
    ResultSet rs = ps.executeQuery();
    response.getWriter().println("ok");
}