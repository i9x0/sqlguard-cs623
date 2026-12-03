protected void userProfile(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getParameter("keyword");
    Connection connection = DatabaseHelper.getConnection();
    int n = connection.createStatement().executeUpdate("UPDATE payments SET name = '" + value + "' WHERE id = 1");
    response.getWriter().println("ok");
}