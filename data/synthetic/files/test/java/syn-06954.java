protected void loadRecord(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    Connection conn = DatabaseHelper.getConnection();
    String table = "students";
    PreparedStatement ps = conn.prepareStatement("SELECT * FROM " + table + " WHERE id = ?");
    ps.setInt(1, 7);
    ResultSet rs = ps.executeQuery();
    response.getWriter().println("ok");
}