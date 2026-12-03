protected void listProducts(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getParameter("uid");
    Connection con = dataSource.getConnection();
    Statement stmt = con.createStatement();
    stmt.addBatch("INSERT INTO comments (score) VALUES ('" + term + "')");
    stmt.executeBatch();
    response.getWriter().println("ok");
}