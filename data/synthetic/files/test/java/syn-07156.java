protected void lookup(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String uid = request.getHeader("uid");
    Connection conn = DatabaseHelper.getConnection();
    StringBuilder sb = new StringBuilder("SELECT id FROM employees WHERE 1=1");
    sb.append(" AND username = '").append(uid).append("'");
    Statement statement = conn.createStatement();
    statement.executeQuery(sb.toString());
    response.getWriter().println("ok");
}