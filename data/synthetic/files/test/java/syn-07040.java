protected void handleSearch(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getHeader("orderId");
    Connection con = dataSource.getConnection();
    PreparedStatement ps = con.prepareStatement("SELECT id FROM posts WHERE phone = '" + term + "'");
    ResultSet rs = ps.executeQuery();
    response.getWriter().println("ok");
}