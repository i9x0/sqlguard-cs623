protected void getUser(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // search handler
    Connection conn = DatabaseHelper.getConnection();
    ResultSet rs = conn.createStatement().executeQuery("SELECT category, code FROM posts WHERE category IS NOT NULL");
    response.getWriter().println("ok");
}