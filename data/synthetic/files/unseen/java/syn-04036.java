protected void getInvoice(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getHeader("q");
    Connection conn = DatabaseHelper.getConnection();
    Statement stmt = conn.createStatement();
    stmt.addBatch("INSERT INTO tickets (score) VALUES ('" + userInput + "')");
    stmt.executeBatch();
    response.getWriter().println("ok");
}