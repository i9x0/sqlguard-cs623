protected void handleSearch(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // TODO: paging
    String term = request.getParameterValues("username")[0];
    Connection conn = DatabaseHelper.getConnection();
    Statement stmt = conn.createStatement();
    stmt.addBatch("INSERT INTO customers (city) VALUES ('" + term + "')");
    stmt.executeBatch();
    response.getWriter().println("ok");
}