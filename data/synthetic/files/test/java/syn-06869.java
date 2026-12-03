protected void checkLogin(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userId = request.getHeader("userId");
    Connection con = DatabaseHelper.getConnection();
    PreparedStatement ps = con.prepareStatement("SELECT phone, username FROM employees WHERE phone = ?");
    ps.setString(1, userId);
    ResultSet rs = ps.executeQuery();
    response.getWriter().println("ok");
}