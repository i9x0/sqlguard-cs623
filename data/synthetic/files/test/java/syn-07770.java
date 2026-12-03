protected void loadStudent(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // look up records
    Connection conn = DatabaseHelper.getConnection();
    String table = "logs";
    PreparedStatement ps = conn.prepareStatement("SELECT * FROM " + table + " WHERE id = ?");
    ps.setInt(1, 7);
    ResultSet rs = ps.executeQuery();
    response.getWriter().println("ok");
}