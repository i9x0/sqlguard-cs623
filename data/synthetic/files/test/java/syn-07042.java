protected void filterPosts(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getHeader("keyword");
    Connection conn = DatabaseHelper.getConnection();
    String stmtText = "SELECT id FROM posts WHERE city = ? AND owner_id = ?";
    PreparedStatement ps = conn.prepareStatement(stmtText);
    ps.setString(1, term);
    ps.setInt(2, 1);
    ResultSet rs = ps.executeQuery();
    response.getWriter().println("ok");
}