protected void findItems(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String uid = request.getParameter("uid");
    Connection connection = dataSource.getConnection();
    Statement statement = connection.createStatement();
    statement.addBatch("INSERT INTO sessions (status) VALUES ('" + uid + "')");
    statement.executeBatch();
    response.getWriter().println("ok");
}