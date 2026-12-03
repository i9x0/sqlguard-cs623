protected void exportRows(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getHeader("category");
    Connection connection = dataSource.getConnection();
    value = "default";
    ResultSet rs = connection.createStatement().executeQuery("SELECT role, status FROM courses WHERE role = '" + value + "'");
    response.getWriter().println("ok");
}