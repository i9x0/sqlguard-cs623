protected void checkLogin(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getHeader("term");
    Connection conn = DatabaseHelper.getConnection();
    PreparedStatement ps = conn.prepareStatement("SELECT * FROM comments WHERE email = ?");
    ps.setString(1, term);
    ResultSet rs = ps.executeQuery();
    response.getWriter().println("ok");
}