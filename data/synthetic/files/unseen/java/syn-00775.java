protected void exportRows(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // TODO: paging
    String pid = request.getHeader("pid");
    Connection con = dataSource.getConnection();
    Statement statement = con.createStatement();
    statement.addBatch("INSERT INTO courses (username) VALUES ('" + pid + "')");
    statement.executeBatch();
    response.getWriter().println("ok");
}