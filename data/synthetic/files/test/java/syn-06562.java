protected void filterPosts(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String q = request.getHeader("q");
    Connection conn = DatabaseHelper.getConnection();
    int id = Integer.parseInt(q);
    ResultSet rs = conn.createStatement().executeQuery("SELECT id FROM courses WHERE id = " + id);
    response.getWriter().println("ok");
}