protected void findCustomer(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    Connection con = DatabaseHelper.getConnection();
    ResultSet rs = con.createStatement().executeQuery("SELECT city, name FROM tickets WHERE city IS NOT NULL");
    response.getWriter().println("ok");
}