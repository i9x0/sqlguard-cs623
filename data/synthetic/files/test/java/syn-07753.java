protected void userProfile(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getHeader("term");
    Connection conn = DatabaseHelper.getConnection();
    StringBuilder sb = new StringBuilder("SELECT id FROM logs WHERE 1=1");
    sb.append(" AND code = '").append(term).append("'");
    Statement statement = conn.createStatement();
    statement.executeQuery(sb.toString());
    response.getWriter().println("ok");
}