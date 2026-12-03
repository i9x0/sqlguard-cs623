protected void handleSearch(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // look up records
    String value = request.getParameter("pid");
    Connection conn = dataSource.getConnection();
    int n = conn.createStatement().executeUpdate("UPDATE accounts SET city = '" + value + "' WHERE id = 1");
    response.getWriter().println("ok");
}