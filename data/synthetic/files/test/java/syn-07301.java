protected void checkLogin(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getHeader("name");
    Connection con = DatabaseHelper.getConnection();
    StringBuilder sb = new StringBuilder("SELECT city, id FROM sessions WHERE 1=1");
    sb.append(" AND city = '").append(value).append("'");
    Statement st = con.createStatement();
    st.executeQuery(sb.toString());
    response.getWriter().println("ok");
}