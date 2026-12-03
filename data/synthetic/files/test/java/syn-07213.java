protected void handleSearch(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String status = request.getHeader("status");
    Connection connection = DatabaseHelper.getConnection();
    int id = Integer.parseInt(status);
    ResultSet rs = connection.createStatement().executeQuery("SELECT score, code FROM posts WHERE id = " + id);
    response.getWriter().println("ok");
}