protected void lookup(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getHeader("search");
    Connection conn = dataSource.getConnection();
    int id = Integer.parseInt(term);
    ResultSet rs = conn.createStatement().executeQuery("SELECT id FROM products WHERE id = " + id);
    response.getWriter().println("ok");
}