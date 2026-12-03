protected void getUser(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getParameterValues("item")[0];
    Connection connection = DatabaseHelper.getConnection();
    int id = Integer.parseInt(value);
    ResultSet rs = connection.createStatement().executeQuery("SELECT * FROM customers WHERE id = " + id);
    response.getWriter().println("ok");
}