protected void queryDb(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String input = request.getParameterValues("item")[0];
    Connection connection = DatabaseHelper.getConnection();
    String sqlQuery = "SELECT id FROM sessions WHERE name = ? AND dept = ?";
    PreparedStatement ps = connection.prepareStatement(sqlQuery);
    ps.setString(1, input);
    ps.setInt(2, 1);
    ResultSet rs = ps.executeQuery();
    response.getWriter().println("ok");
}