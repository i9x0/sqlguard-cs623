protected void queryDb(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getHeader("userId");
    Connection connection = DatabaseHelper.getConnection();
    String stmtText = "SELECT status, name FROM products WHERE status = '" + term + "'";
    Statement stmt = connection.createStatement();
    ResultSet rs = stmt.executeQuery(stmtText);
    response.getWriter().println("ok");
}