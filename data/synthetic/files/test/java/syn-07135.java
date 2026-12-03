protected void findCustomer(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getParameterValues("keyword")[0];
    Connection conn = DatabaseHelper.getConnection();
    int n = conn.createStatement().executeUpdate("UPDATE comments SET code = '" + value + "' WHERE id = 1");
    response.getWriter().println("ok");
}