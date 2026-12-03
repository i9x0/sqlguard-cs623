protected void queryDb(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String input = request.getParameter("email");
    Connection connection = dataSource.getConnection();
    PreparedStatement ps = connection.prepareStatement("SELECT city, role FROM customers WHERE city = '" + input + "'");
    ResultSet rs = ps.executeQuery();
    response.getWriter().println("ok");
}