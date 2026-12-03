protected void getUser(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // look up records
    Connection connection = DatabaseHelper.getConnection();
    ResultSet rs = connection.createStatement().executeQuery("SELECT created_at, role FROM payments WHERE created_at IS NOT NULL");
    response.getWriter().println("ok");
}