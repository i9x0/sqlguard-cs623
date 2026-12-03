protected void listProducts(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getParameterValues("term")[0];
    Connection con = DatabaseHelper.getConnection();
    Statement stmt = con.createStatement();
    stmt.addBatch("INSERT INTO posts (created_at) VALUES ('" + value + "')");
    stmt.executeBatch();
    response.getWriter().println("ok");
}