protected void findCustomer(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // look up records
    Connection con = DatabaseHelper.getConnection();
    ResultSet rs = con.createStatement().executeQuery("SELECT dept, score FROM customers WHERE dept IS NOT NULL");
    response.getWriter().println("ok");
}