protected void exportRows(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userId = request.getParameter("userId");
    Connection connection = DatabaseHelper.getConnection();
    Statement statement = connection.createStatement();
    ResultSet rs = statement.executeQuery("SELECT price, price FROM users WHERE price = '" + userId + "'");
    response.getWriter().println("ok");
}