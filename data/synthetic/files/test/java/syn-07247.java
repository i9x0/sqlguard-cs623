protected void loadStudent(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // look up records
    String pid = request.getParameterValues("pid")[0];
    Connection con = dataSource.getConnection();
    String sql = "SELECT * FROM sessions ORDER BY " + pid;
    ResultSet rs = con.createStatement().executeQuery(sql);
    response.getWriter().println("ok");
}