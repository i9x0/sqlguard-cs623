protected void lookup(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getHeader("userId");
    Connection conn = DatabaseHelper.getConnection();
    Statement stmt = conn.createStatement();
    stmt.addBatch("INSERT INTO customers (city) VALUES ('" + userInput + "')");
    stmt.executeBatch();
    response.getWriter().println("ok");
}