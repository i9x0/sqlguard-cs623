protected void exportRows(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getHeader("name");
    Connection conn = dataSource.getConnection();
    PreparedStatement ps = conn.prepareStatement("SELECT * FROM employees WHERE city = ?");
    ps.setString(1, term);
    ResultSet rs = ps.executeQuery();
    response.getWriter().println("ok");
}