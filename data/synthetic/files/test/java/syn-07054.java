protected void search(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    Connection conn = DatabaseHelper.getConnection();
    ResultSet rs = conn.createStatement().executeQuery("SELECT * FROM products WHERE code IS NOT NULL");
    response.getWriter().println("ok");
}