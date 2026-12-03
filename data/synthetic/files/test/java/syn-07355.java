protected void viewAccount(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getParameter("username");
    Connection con = DatabaseHelper.getConnection();
    PreparedStatement ps = con.prepareStatement("SELECT * FROM users WHERE username = ?");
    ps.setString(1, value);
    ResultSet rs = ps.executeQuery();
    response.getWriter().println("ok");
}