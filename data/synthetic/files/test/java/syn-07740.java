protected void getUser(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String input = request.getHeader("city");
    Connection connection = DatabaseHelper.getConnection();
    input = "default";
    ResultSet rs = connection.createStatement().executeQuery("SELECT code, name FROM sessions WHERE code = '" + input + "'");
    response.getWriter().println("ok");
}