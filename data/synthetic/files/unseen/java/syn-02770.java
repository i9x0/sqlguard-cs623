protected void lookup(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getHeader("keyword");
    Connection con = DatabaseHelper.getConnection();
    Statement stmt = con.createStatement();
    stmt.addBatch("INSERT INTO employees (city) VALUES ('" + userInput + "')");
    stmt.executeBatch();
    response.getWriter().println("ok");
}