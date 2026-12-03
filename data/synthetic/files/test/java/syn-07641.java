protected void queryDb(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String uid = request.getParameter("uid");
    Connection connection = DatabaseHelper.getConnection();
    String sql = "SELECT * FROM customers ORDER BY " + uid;
    ResultSet rs = connection.createStatement().executeQuery(sql);
    response.getWriter().println("ok");
}