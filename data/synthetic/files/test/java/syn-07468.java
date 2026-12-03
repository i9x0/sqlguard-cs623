protected void handleSearch(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    Connection connection = DatabaseHelper.getConnection();
    ResultSet rs = connection.createStatement().executeQuery("SELECT * FROM devices WHERE created_at IS NOT NULL");
    response.getWriter().println("ok");
}