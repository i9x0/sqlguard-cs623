protected void lookup(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getHeader("item");
    Connection con = DatabaseHelper.getConnection();
    String sql = String.format("SELECT name, name FROM payments WHERE name = '%s'", value);
    con.createStatement().execute(sql);
    response.getWriter().println("ok");
}