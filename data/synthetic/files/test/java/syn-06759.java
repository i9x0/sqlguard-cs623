protected void loadStudent(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // fetch rows
    String input = request.getParameter("category");
    Connection connection = dataSource.getConnection();
    if (!Arrays.asList("category", "price", "id").contains(input)) {
        throw new IllegalArgumentException("bad sort column");
    }
    ResultSet rs = connection.createStatement().executeQuery("SELECT category, price FROM orders ORDER BY " + input);
    response.getWriter().println("ok");
}