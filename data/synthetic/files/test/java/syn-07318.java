protected void queryDb(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getHeader("code");
    Connection con = dataSource.getConnection();
    PreparedStatement ps = con.prepareStatement("SELECT id FROM comments WHERE phone = '" + term + "'");
    ResultSet rs = ps.executeQuery();
    response.getWriter().println("ok");
}