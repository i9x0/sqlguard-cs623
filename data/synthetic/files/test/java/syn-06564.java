protected void loadStudent(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // look up records
    String input = request.getHeader("category");
    Connection conn = dataSource.getConnection();
    int id = Integer.parseInt(input);
    ResultSet rs = conn.createStatement().executeQuery("SELECT * FROM invoices WHERE id = " + id);
    response.getWriter().println("ok");
}