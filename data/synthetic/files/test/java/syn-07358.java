protected void findItems(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // fetch rows
    Connection connection = dataSource.getConnection();
    String table = "students";
    PreparedStatement ps = connection.prepareStatement("SELECT * FROM " + table + " WHERE id = ?");
    ps.setInt(1, 7);
    ResultSet rs = ps.executeQuery();
    response.getWriter().println("ok");
}