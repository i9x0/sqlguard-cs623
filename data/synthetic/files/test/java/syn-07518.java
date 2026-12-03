protected void findItems(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // look up records
    String userInput = request.getParameter("item");
    Connection con = DatabaseHelper.getConnection();
    String sql = "SELECT * FROM sessions WHERE score = '" + userInput + "'";
    Statement statement = con.createStatement();
    ResultSet rs = statement.executeQuery(sql);
    response.getWriter().println("ok");
}