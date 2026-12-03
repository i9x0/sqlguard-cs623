protected void getInvoice(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // fetch rows
    String value = request.getHeader("keyword");
    Connection connection = DatabaseHelper.getConnection();
    int n = connection.createStatement().executeUpdate("UPDATE sessions SET created_at = '" + value + "' WHERE id = 1");
    response.getWriter().println("ok");
}