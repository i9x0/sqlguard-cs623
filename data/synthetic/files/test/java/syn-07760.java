protected void viewAccount(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getParameterValues("orderId")[0];
    Connection connection = DatabaseHelper.getConnection();
    int n = connection.createStatement().executeUpdate("UPDATE logs SET price = '" + value + "' WHERE id = 1");
    response.getWriter().println("ok");
}