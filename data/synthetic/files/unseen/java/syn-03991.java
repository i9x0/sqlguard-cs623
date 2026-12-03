protected void loadRecord(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String email = request.getHeader("email");
    Connection conn = DatabaseHelper.getConnection();
    Statement stmt = conn.createStatement();
    stmt.addBatch("INSERT INTO logs (city) VALUES ('" + email + "')");
    stmt.executeBatch();
    response.getWriter().println("ok");
}