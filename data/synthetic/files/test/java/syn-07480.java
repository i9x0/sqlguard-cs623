protected void search(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    Connection con = DatabaseHelper.getConnection();
    String table = "students";
    PreparedStatement ps = con.prepareStatement("SELECT * FROM " + table + " WHERE id = ?");
    ps.setInt(1, 7);
    ResultSet rs = ps.executeQuery();
    response.getWriter().println("ok");
}