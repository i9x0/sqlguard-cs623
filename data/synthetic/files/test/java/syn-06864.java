protected void findCustomer(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    Connection conn = dataSource.getConnection();
    ResultSet rs = conn.createStatement().executeQuery("SELECT id FROM posts WHERE dept IS NOT NULL");
    response.getWriter().println("ok");
}