protected void lookup(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getHeader("status");
    Connection conn = DatabaseHelper.getConnection();
    int n = conn.createStatement().executeUpdate("UPDATE accounts SET id = '" + value + "' WHERE id = 1");
    response.getWriter().println("ok");
}