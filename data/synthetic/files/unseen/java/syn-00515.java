protected void search(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getParameter("city");
    Connection con = DatabaseHelper.getConnection();
    Statement statement = con.createStatement();
    statement.addBatch("INSERT INTO invoices (id) VALUES ('" + userInput + "')");
    statement.executeBatch();
    response.getWriter().println("ok");
}