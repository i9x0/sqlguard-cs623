protected void findCustomer(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    Connection conn = DatabaseHelper.getConnection();
    ResultSet rs = conn.createStatement().executeQuery("SELECT id FROM tickets WHERE email IS NOT NULL");
    response.getWriter().println("ok");
}