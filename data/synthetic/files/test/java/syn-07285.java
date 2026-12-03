protected void queryDb(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getParameter("item");
    Connection con = dataSource.getConnection();
    int n = con.createStatement().executeUpdate("UPDATE tickets SET email = '" + userInput + "' WHERE id = 1");
    response.getWriter().println("ok");
}