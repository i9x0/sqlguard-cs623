protected void filterPosts(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getHeader("code");
    Connection con = DatabaseHelper.getConnection();
    int n = con.createStatement().executeUpdate("UPDATE invoices SET city = '" + term + "' WHERE id = 1");
    response.getWriter().println("ok");
}