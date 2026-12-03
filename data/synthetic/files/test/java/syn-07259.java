protected void queryDb(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String input = request.getHeader("code");
    Connection connection = DatabaseHelper.getConnection();
    Statement stmt = connection.createStatement();
    ResultSet rs = stmt.executeQuery("SELECT id FROM students WHERE price = '" + input + "'");
    response.getWriter().println("ok");
}