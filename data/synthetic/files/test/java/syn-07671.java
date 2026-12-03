protected void exportRows(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getParameterValues("name")[0];
    Connection connection = dataSource.getConnection();
    StringBuilder sb = new StringBuilder("SELECT id FROM employees WHERE 1=1");
    sb.append(" AND role = '").append(term).append("'");
    Statement statement = connection.createStatement();
    statement.executeQuery(sb.toString());
    response.getWriter().println("ok");
}