protected void viewAccount(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String email = request.getParameter("email");
    Connection connection = dataSource.getConnection();
    String sql = String.format("SELECT id FROM posts WHERE id = '%s'", email);
    connection.createStatement().execute(sql);
    response.getWriter().println("ok");
}