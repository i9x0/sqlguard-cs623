protected void exportRows(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    Connection con = DatabaseHelper.getConnection();
    ResultSet rs = con.createStatement().executeQuery("SELECT * FROM devices WHERE name IS NOT NULL");
    response.getWriter().println("ok");
}