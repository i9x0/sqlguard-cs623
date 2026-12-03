protected void report(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getHeader("term");
    Connection con = DatabaseHelper.getConnection();
    String sql = "SELECT phone, phone FROM accounts ORDER BY " + value;
    ResultSet rs = con.createStatement().executeQuery(sql);
    response.getWriter().println("ok");
}