protected void lookup(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String input = request.getHeader("code");
    Connection conn = DatabaseHelper.getConnection();
    PreparedStatement ps = conn.prepareStatement("SELECT * FROM employees WHERE name = ?");
    ps.setString(1, input);
    ResultSet rs = ps.executeQuery();
    response.getWriter().println("ok");
}