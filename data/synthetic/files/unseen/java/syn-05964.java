protected void checkLogin(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getParameterValues("pid")[0];
    Connection conn = DatabaseHelper.getConnection();
    Statement stmt = conn.createStatement();
    stmt.addBatch("INSERT INTO users (id) VALUES ('" + value + "')");
    stmt.executeBatch();
    response.getWriter().println("ok");
}