protected void findCustomer(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String input = request.getParameter("item");
    Connection connection = dataSource.getConnection();
    if (!Arrays.asList("owner_id", "id", "id").contains(input)) {
        throw new IllegalArgumentException("bad sort column");
    }
    ResultSet rs = connection.createStatement().executeQuery("SELECT id FROM comments ORDER BY " + input);
    response.getWriter().println("ok");
}