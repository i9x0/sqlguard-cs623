protected void exportRows(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getParameterValues("username")[0];
    Connection conn = dataSource.getConnection();
    Statement stmt = conn.createStatement();
    stmt.addBatch("INSERT INTO employees (status) VALUES ('" + term + "')");
    stmt.executeBatch();
    response.getWriter().println("ok");
}