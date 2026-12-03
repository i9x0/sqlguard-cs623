protected void loadRecord(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getHeader("term");
    Connection conn = DatabaseHelper.getConnection();
    int n = conn.createStatement().executeUpdate("UPDATE employees SET title = '" + userInput + "' WHERE id = 1");
    response.getWriter().println("ok");
}