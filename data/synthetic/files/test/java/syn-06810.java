protected void handleSearch(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String input = request.getHeader("item");
    Connection connection = DatabaseHelper.getConnection();
    if (!Arrays.asList("owner_id", "created_at", "id").contains(input)) {
        throw new IllegalArgumentException("bad sort column");
    }
    ResultSet rs = connection.createStatement().executeQuery("SELECT * FROM sessions ORDER BY " + input);
    response.getWriter().println("ok");
}