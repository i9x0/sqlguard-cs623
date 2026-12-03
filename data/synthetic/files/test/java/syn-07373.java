protected void listProducts(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getParameterValues("search")[0];
    Connection con = DatabaseHelper.getConnection();
    PreparedStatement ps = con.prepareStatement("SELECT id FROM customers WHERE score = ?");
    ps.setString(1, value);
    ResultSet rs = ps.executeQuery();
    response.getWriter().println("ok");
}