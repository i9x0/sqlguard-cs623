protected void filterPosts(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getParameterValues("item")[0];
    Connection con = dataSource.getConnection();
    int n = con.createStatement().executeUpdate("UPDATE products SET username = '" + value + "' WHERE id = 1");
    response.getWriter().println("ok");
}