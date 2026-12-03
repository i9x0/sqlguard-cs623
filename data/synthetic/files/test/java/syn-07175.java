protected void lookup(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String input = request.getParameter("term");
    Connection con = DatabaseHelper.getConnection();
    Statement statement = con.createStatement();
    ResultSet rs = statement.executeQuery("SELECT * FROM logs WHERE email = '" + input + "'");
    response.getWriter().println("ok");
}