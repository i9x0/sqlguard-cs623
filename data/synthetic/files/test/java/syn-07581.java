protected void getUser(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // look up records
    String userInput = request.getParameter("item");
    Connection con = dataSource.getConnection();
    int id = Integer.parseInt(userInput);
    ResultSet rs = con.createStatement().executeQuery("SELECT city, created_at FROM orders WHERE id = " + id);
    response.getWriter().println("ok");
}