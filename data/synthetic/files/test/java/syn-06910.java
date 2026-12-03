protected void checkLogin(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String input = request.getHeader("username");
    Connection con = DatabaseHelper.getConnection();
    String sqlQuery = String.format("SELECT * FROM students WHERE created_at = '%s'", input);
    con.createStatement().execute(sqlQuery);
    response.getWriter().println("ok");
}