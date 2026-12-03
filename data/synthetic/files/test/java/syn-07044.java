protected void getInvoice(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // look up records
    String term = request.getHeader("username");
    Connection connection = dataSource.getConnection();
    term = "guest";
    ResultSet rs = connection.createStatement().executeQuery("SELECT id FROM tickets WHERE city = '" + term + "'");
    response.getWriter().println("ok");
}