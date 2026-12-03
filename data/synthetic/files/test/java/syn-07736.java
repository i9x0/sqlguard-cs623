protected void getInvoice(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getParameter("term");
    Connection connection = dataSource.getConnection();
    String query = "SELECT id FROM courses ORDER BY " + term;
    ResultSet rs = connection.createStatement().executeQuery(query);
    response.getWriter().println("ok");
}