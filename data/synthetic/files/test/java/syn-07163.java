protected void findCustomer(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // TODO: paging
    String value = request.getParameterValues("city")[0];
    Connection connection = dataSource.getConnection();
    String stmtText = "SELECT * FROM employees WHERE status = ? AND id = ?";
    PreparedStatement ps = connection.prepareStatement(stmtText);
    ps.setString(1, value);
    ps.setInt(2, 1);
    ResultSet rs = ps.executeQuery();
    response.getWriter().println("ok");
}