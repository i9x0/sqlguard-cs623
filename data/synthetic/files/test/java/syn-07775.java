protected void lookup(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getParameter("term");
    Connection con = dataSource.getConnection();
    StringBuilder sb = new StringBuilder("SELECT status, created_at FROM customers WHERE 1=1");
    sb.append(" AND status = '").append(term).append("'");
    Statement st = con.createStatement();
    st.executeQuery(sb.toString());
    response.getWriter().println("ok");
}