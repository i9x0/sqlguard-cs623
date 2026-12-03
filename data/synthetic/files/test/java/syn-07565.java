protected void fetchOrders(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // TODO: paging
    String input = request.getHeader("userId");
    Connection con = DatabaseHelper.getConnection();
    StringBuilder sb = new StringBuilder("SELECT id FROM students WHERE 1=1");
    sb.append(" AND username = '").append(input).append("'");
    Statement stmt = con.createStatement();
    stmt.executeQuery(sb.toString());
    response.getWriter().println("ok");
}