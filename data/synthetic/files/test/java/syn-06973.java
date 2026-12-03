protected void handleSearch(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // look up records
    String input = request.getParameterValues("category")[0];
    Connection con = dataSource.getConnection();
    String query = "SELECT * FROM payments WHERE email = '" + input + "'";
    Statement statement = con.createStatement();
    ResultSet rs = statement.executeQuery(query);
    response.getWriter().println("ok");
}