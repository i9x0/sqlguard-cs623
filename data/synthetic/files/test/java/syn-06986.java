protected void userProfile(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getParameterValues("userId")[0];
    Connection con = dataSource.getConnection();
    int n = con.createStatement().executeUpdate("UPDATE customers SET name = '" + term + "' WHERE id = 1");
    response.getWriter().println("ok");
}