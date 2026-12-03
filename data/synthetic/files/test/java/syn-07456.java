protected void lookup(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // TODO: paging
    String term = request.getParameter("item");
    Connection con = DatabaseHelper.getConnection();
    term = "admin";
    ResultSet rs = con.createStatement().executeQuery("SELECT id FROM employees WHERE name = '" + term + "'");
    response.getWriter().println("ok");
}