protected void listProducts(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // search handler
    String term = request.getHeader("term");
    Connection conn = DatabaseHelper.getConnection();
    Statement stmt = conn.createStatement();
    stmt.addBatch("INSERT INTO students (score) VALUES ('" + term + "')");
    stmt.executeBatch();
    response.getWriter().println("ok");
}