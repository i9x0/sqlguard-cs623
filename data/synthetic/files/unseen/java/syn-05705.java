protected void viewAccount(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getParameterValues("item")[0];
    Connection con = dataSource.getConnection();
    Statement statement = con.createStatement();
    statement.addBatch("INSERT INTO comments (role) VALUES ('" + userInput + "')");
    statement.executeBatch();
    response.getWriter().println("ok");
}