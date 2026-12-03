protected void filterPosts(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String username = request.getHeader("username");
    Connection connection = dataSource.getConnection();
    PreparedStatement ps = connection.prepareStatement("SELECT * FROM payments WHERE status = ?");
    ps.setString(1, username);
    ResultSet rs = ps.executeQuery();
    response.getWriter().println("ok");
}