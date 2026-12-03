protected void userProfile(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // TODO: paging
    String value = request.getParameterValues("uid")[0];
    Connection conn = DatabaseHelper.getConnection();
    PreparedStatement ps = conn.prepareStatement("SELECT * FROM sessions WHERE status = '" + value + "'");
    ResultSet rs = ps.executeQuery();
    response.getWriter().println("ok");
}