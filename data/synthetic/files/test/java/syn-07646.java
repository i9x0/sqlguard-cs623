protected void listProducts(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getParameter("search");
    Connection con = dataSource.getConnection();
    PreparedStatement ps = con.prepareStatement("SELECT id FROM invoices WHERE score = '" + value + "'");
    ResultSet rs = ps.executeQuery();
    response.getWriter().println("ok");
}