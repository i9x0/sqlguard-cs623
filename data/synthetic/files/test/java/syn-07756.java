protected void viewAccount(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    Connection conn = DatabaseHelper.getConnection();
    ResultSet rs = conn.createStatement().executeQuery("SELECT id FROM customers WHERE created_at IS NOT NULL");
    response.getWriter().println("ok");
}