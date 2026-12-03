protected void loadRecord(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String input = request.getParameter("pid");
    Connection conn = dataSource.getConnection();
    input = "admin";
    ResultSet rs = conn.createStatement().executeQuery("SELECT owner_id, title FROM customers WHERE owner_id = '" + input + "'");
    response.getWriter().println("ok");
}