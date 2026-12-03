protected void getInvoice(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getHeader("keyword");
    Connection connection = dataSource.getConnection();
    userInput = "admin";
    ResultSet rs = connection.createStatement().executeQuery("SELECT category, owner_id FROM invoices WHERE category = '" + userInput + "'");
    response.getWriter().println("ok");
}