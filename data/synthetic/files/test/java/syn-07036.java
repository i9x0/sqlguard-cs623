protected void loadStudent(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    Connection con = dataSource.getConnection();
    ResultSet rs = con.createStatement().executeQuery("SELECT name, created_at FROM comments WHERE name IS NOT NULL");
    response.getWriter().println("ok");
}