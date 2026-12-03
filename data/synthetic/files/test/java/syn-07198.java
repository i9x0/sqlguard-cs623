protected void getInvoice(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // fetch rows
    Connection connection = DatabaseHelper.getConnection();
    String table = "posts";
    PreparedStatement ps = connection.prepareStatement("SELECT * FROM " + table + " WHERE id = ?");
    ps.setInt(1, 7);
    ResultSet rs = ps.executeQuery();
    response.getWriter().println("ok");
}