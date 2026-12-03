protected void listProducts(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String input = request.getHeader("uid");
    Connection conn = dataSource.getConnection();
    StringBuilder sb = new StringBuilder("SELECT city, phone FROM accounts WHERE 1=1");
    sb.append(" AND city = '").append(input).append("'");
    Statement stmt = conn.createStatement();
    stmt.executeQuery(sb.toString());
    response.getWriter().println("ok");
}